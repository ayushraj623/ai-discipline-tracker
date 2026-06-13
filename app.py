from flask import Flask, render_template, request, redirect, url_for
import sqlite3
import os

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'

def init_db():
    conn = sqlite3.connect('tracker.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS daily_records (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            record_date TEXT,
            study TEXT,
            english TEXT,
            gym TEXT,
            food TEXT,
            journal TEXT,
            screenshot_path TEXT
        )
    ''')
    conn.commit()
    conn.close()

@app.route('/', methods=['GET', 'POST'])
def home():
    success = False
    if request.method == 'POST':
        date = request.form.get('date')
        study = request.form.get('study', 'No')
        english = request.form.get('english', 'No')
        gym = request.form.get('gym', 'No')
        food = request.form.get('food')
        journal = request.form.get('journal')
        
        screenshot_file = request.files['screentime']
        screenshot_path = ""
        
        if screenshot_file and screenshot_file.filename != '':
            filename = f"{date}_{screenshot_file.filename}"
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            screenshot_file.save(filepath)
            screenshot_path = filename

        conn = sqlite3.connect('tracker.db')
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO daily_records (record_date, study, english, gym, food, journal, screenshot_path)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        ''', (date, study, english, gym, food, journal, screenshot_path))
        conn.commit()
        conn.close()
        success = True

    return render_template('index.html', success=success)

@app.route('/dashboard')
def dashboard():
    conn = sqlite3.connect('tracker.db')
    cursor = conn.cursor()
    # Data ko chronological order mein lene ke liye ASC lagaya hai for graphs
    cursor.execute("SELECT * FROM daily_records ORDER BY record_date ASC")
    records = cursor.fetchall()
    conn.close()

    # --- GRAPH DATA PREPARATION ---
    dates = []
    productivity_scores = []
    
    for row in records:
        dates.append(row[1])
        # Score calculation: Yes = 1, No = 0
        score = 0
        if row[2] == 'Yes': score += 1 # Study
        if row[3] == 'Yes': score += 1 # English
        if row[4] == 'Yes': score += 1 # Gym
        productivity_scores.append(score)

    # --- BASIC AI INSIGHT LOGIC ---
    ai_insight = "System abhi naya hai. Ek baar 3-4 din ka data daalo, phir main tumhari habits analyze karunga!"
    if len(records) >= 3:
        total_days = len(records)
        study_days = sum(1 for r in records if r[2] == 'Yes')
        consistency = (study_days / total_days) * 100
        
        # Checking correlation between Poor Diet and Missing Study
        poor_diet_no_study = sum(1 for r in records if (r[5] == 'Poor' or r[5] == 'Average') and r[2] == 'No')
        
        if poor_diet_no_study > 0:
            ai_insight = f"🧠 AI Alert: Maine notice kiya hai ki jis din tumhari diet 'Average' ya 'Poor' hoti hai, us din tumhari padhai chhutne ke chances badh jate hain. Khane par dhyan do!"
        elif consistency >= 80:
            ai_insight = f"🔥 AI Analysis: Brilliant! Tumhara study consistency rate {consistency:.1f}% chal raha hai. Tum ekdum right track par ho."
        else:
            ai_insight = f"📊 AI Insight: Tumhari study consistency {consistency:.1f}% hai. Ise 80% ke upar le jane ka target rakho!"

    # Template ko reverse order mein records bhejne hain taaki latest upar dikhe
    reversed_records = list(reversed(records))
    
    return render_template('dashboard.html', 
                           records=reversed_records, 
                           graph_dates=dates, 
                           graph_scores=productivity_scores,
                           ai_insight=ai_insight)

@app.route('/delete/<int:id>')
def delete_record(id):
    conn = sqlite3.connect('tracker.db')
    cursor = conn.cursor()
    cursor.execute("DELETE FROM daily_records WHERE id=?", (id,))
    conn.commit()
    conn.close()
    return redirect(url_for('dashboard'))

if __name__ == '__main__':
    import os
    if not os.path.exists(app.config['UPLOAD_FOLDER']):
        os.makedirs(app.config['UPLOAD_FOLDER'])
    init_db()
    app.run(debug=True, port=5000)