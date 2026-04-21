from flask import Flask, render_template_string, request, redirect, url_for, session
app = Flask(__name__)
app.secret_key='secret123'
users={}
style='''<style>body{font-family:Arial;background:#eef4ff;margin:0;padding:0}.nav{background:#1565c0;color:#fff;padding:15px;text-align:center;font-size:24px}.box{max-width:700px;margin:30px auto;background:#fff;padding:25px;border-radius:12px;box-shadow:0 0 10px rgba(0,0,0,.1)}input,button{width:100%;padding:10px;margin:8px 0;border:1px solid #ccc;border-radius:8px}button{background:#1565c0;color:#fff;border:none}a{text-decoration:none;color:#1565c0}.q{padding:10px 0;border-bottom:1px solid #eee}</style>'''
 
def page(content):
    return render_template_string(f"<html><head><title>AI Personality</title>{style}</head><body><div class='nav'>AI Personality Detector</div><div class='box'>{content}</div></body></html>")
 
@app.route('/')
def home():
    return page("<h2>Welcome</h2><p><a href='/login'>Login</a> | <a href='/register'>Register</a></p>")
 
@app.route('/register',methods=['GET','POST'])
def register():
    if request.method=='POST':
        users[request.form['u']]=request.form['p']
        return redirect('/login')
    return page("<h2>Register</h2><form method='post'><input name='u' placeholder='Username' required><input type='password' name='p' placeholder='Password' required><button>Register</button></form>")
 
@app.route('/login',methods=['GET','POST'])
def login():
    if request.method=='POST':
        u=request.form['u']; p=request.form['p']
        if users.get(u)==p:
            session['user']=u
            return redirect('/dashboard')
    return page("<h2>Login</h2><form method='post'><input name='u' placeholder='Username' required><input type='password' name='p' placeholder='Password' required><button>Login</button></form>")
 
@app.route('/dashboard')
def dashboard():
    return page("<h2>Dashboard</h2><p><a href='/mcq'>Start MCQ Test</a></p><p><a href='/upload'>Upload Documents</a></p>")
 
@app.route('/mcq',methods=['GET','POST'])
def mcq():
    qs=['I enjoy meeting people','I prefer alone time','I speak first in groups','I feel tired after parties','I enjoy teamwork']
    if request.method=='POST':
        score=0
        for i in range(len(qs)):
            score+=int(request.form.get(str(i),0))
        session['mcq']=score
        return redirect('/result')
    h="<h2>MCQ Test</h2><form method='post'>"
    for i,q in enumerate(qs):
        h+=f"<div class='q'>{q}<br><input type='radio' name='{i}' value='1' required> Yes <input type='radio' name='{i}' value='0'> No</div>"
    h+="<button>Submit</button></form>"
    return page(h)
 
@app.route('/upload',methods=['GET','POST'])
def upload():
    if request.method=='POST':
        f=request.files['file']
        name=f.filename.lower()
        data=f.read().decode(errors='ignore') if name.endswith('.pdf') or name.endswith('.docx') or name.endswith('.txt') else ''
        txt=data.lower()
        ext=sum(txt.count(w) for w in ['friends','party','talk','people','team'])
        intro=sum(txt.count(w) for w in ['alone','quiet','read','think','self'])
        session['voice']=ext-intro
        return redirect('/result')
    return page("<h2>Upload Document</h2><form method='post' enctype='multipart/form-data'><input type='file' name='file' accept='.pdf,.docx,.jpg' required><button>Analyze File</button></form>")
 
@app.route('/result')
def result():
    score=session.get('mcq',0)+session.get('voice',0)
    res='Ambivert'
    if score>=3: res='Extrovert'
    elif score<=1: res='Introvert'
    return page(f"<h2>Final Result</h2><h1>{res}</h1><p>Score: {score}</p><p><a href='/dashboard'>Back Dashboard</a></p>")
 
app.run(host='0.0.0.0',port=5000,debug=False)
