from flask import Flask, render_template, request, jsonify
import re, requests

app = Flask(__name__)


@app.route('/api/college', methods=['GET'])
def college_api():
    colleges = {
        "Chandigarh University": {
            "location": "Gharuan, Mohali, Punjab, India",
            "courses": ["B.Tech (CSE, ECE, ME, Civil, AI-ML)", "BBA", "MBA", "MCA", "BCA", "Law", "B.Pharm"],
            "fees": {
                "B.Tech": "₹1,60,000 per year",
                "MBA": "₹2,00,000 per year",
                "BBA": "₹1,10,000 per year",
                "MCA": "₹1,20,000 per year",
                "BCA": "₹90,000 per year"
            },
            "admission_process": "Apply online through the Chandigarh University Admission Portal https://www.cuchd.in  Appear for CUCET scholarship test and counseling.",
            "facilities": ["Wi-Fi Campus", "Hostel", "Library", "Sports Complex", "Cafeteria", "Labs", "Auditorium"],
            "faculty": ["Dr. R.S. Bawa", "Prof. Harpreet Singh", "Dr. Suman Sharma", "Prof. Amanjot Kaur"],
            "features": ["NAAC A+ Accredited", "Global Exchange Programs", "100% Placement Assistance", "Innovation Lab", "CUCET Scholarships"]
        },
        "Rayat Bahra University": {
            "location": "Sahauran, Mohali, Punjab, India",
            "courses": ["B.Tech", "B.Sc", "B.Pharm", "MBA", "LLB", "BCA"],
            "fees": {
                "B.Tech": "₹1,30,000 per year",
                "MBA": "₹1,60,000 per year",
                "BCA": "₹85,000 per year",
                "LLB": "₹90,000 per year"
            },
            "admission_process": "Apply through official site https://rbuchd.in or visit campus for counseling. Admission based on merit and entrance scores.",
            "facilities": ["Smart Classrooms", "Labs", "Sports Ground", "Hostel", "Transport", "Canteen"],
            "faculty": ["Dr. Gurvinder Singh", "Prof. Jasleen Kaur", "Dr. Rajesh Saini", "Asst. Prof. Taranjeet Kaur"],
            "features": ["Research Center", "Industry Tie-ups", "Internship Programs", "Placement Cell"]
        },
        "Lovely Professional University": {
            "location": "Phagwara, Punjab, India",
            "courses": ["B.Tech (CSE, IT, Civil, Mechanical)", "MBA", "M.Tech", "BCA", "BBA", "B.Sc"],
            "fees": {
                "B.Tech": "₹1,90,000 per year",
                "MBA": "₹2,40,000 per year",
                "BCA": "₹1,10,000 per year"
            },
            "admission_process": "Register at https://www.lpu.in Apply for LPUNEST exam and complete online counseling and document verification.",
            "facilities": ["Smart Campus", "Hostel", "Wi-Fi", "Library", "Gym", "Labs"],
            "faculty": ["Dr. Ashok Mittal", "Prof. Monica Sharma", "Dr. Gagandeep Kaur"],
            "features": ["AI & Data Science Labs", "International Collaborations", "Global Placement Partners", "Start-up Incubator"]
        },
        "MM University Mullana": {
            "location": "Mullana, Ambala, Haryana, India",
            "courses": ["B.Tech", "MBBS", "MBA", "M.Tech", "B.Pharm", "BCA"],
            "fees": {
                "B.Tech": "₹1,40,000 per year",
                "MBA": "₹1,70,000 per year",
                "MBBS": "₹18,00,000 per year"
            },
            "admission_process": "Apply via official website https://www.mmumullana.org or through national-level exams (JEE/NEET). Attend counseling.",
            "facilities": ["Medical College", "Hostel", "Sports Complex", "Library", "Hospital", "Transport"],
            "faculty": ["Dr. Rajesh Bhaskar", "Prof. Neha Garg", "Dr. Suresh Mehta", "Prof. Aman Sharma"],
            "features": ["UGC Approved", "NABL Accredited Labs", "Hospital Training", "Placement Cell"]
        }
    }
    return jsonify(colleges)


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/get', methods=['POST'])
def get_response():
    user_msg = request.form['msg'].lower()
    selected_college = request.form.get('college', '').strip()

    data = requests.get("http://127.0.0.1:5000/api/college").json()

    if selected_college not in data:
        selected_college = "Chandigarh University"

    info = data[selected_college]

    
    if "course" in user_msg:
        reply = f"<b>{selected_college}</b> offers: " + ", ".join(info["courses"])
    elif "fee" in user_msg:
        fees = "<br>".join([f"<b>{k}</b>: {v}" for k, v in info["fees"].items()])
        reply = f"<b>Fee structure:</b><br>{fees}"
    elif "admission" in user_msg or "apply" in user_msg:
        text = re.sub(r'(https?://[^\s]+)', r'<a href="\1" target="_blank">\1</a>', info["admission_process"])
        reply = text
    elif "faculty" in user_msg:
        reply = "<b>Faculty:</b> " + ", ".join(info["faculty"])
    elif "facility" in user_msg or "campus" in user_msg:
        reply = "<b>Facilities:</b> " + ", ".join(info["facilities"])
    elif "feature" in user_msg:
        reply = "<b>Features:</b> " + ", ".join(info["features"])
    elif "location" in user_msg:
        reply = f"<b>{selected_college}</b> is located in {info['location']}."
    elif "college" in user_msg or "list" in user_msg:
        reply = "<b>Available colleges:</b> " + ", ".join(data.keys())
    else:
        reply = f"I’m <b>Shiksha Bot 🤖</b>! You selected <b>{selected_college}</b>. Ask about courses, fees, admission, or facilities."

    return jsonify({"response": reply})

if __name__ == '__main__':
    app.run(debug=True)
