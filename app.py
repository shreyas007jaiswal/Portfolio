from flask import Flask, render_template, request, redirect, url_for, flash, session
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-here-change-in-production'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///portfolio.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Hardcoded admin credentials (no database needed)
ADMIN_USERNAME = 'admin'
ADMIN_PASSWORD = 'admin123'

# Database Models (Simplified - No User table needed!)
class Project(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, nullable=False)
    tech_stack = db.Column(db.String(300))
    start_date = db.Column(db.String(50))
    end_date = db.Column(db.String(50))
    category = db.Column(db.String(50))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class Skill(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    category = db.Column(db.String(50), nullable=False)
    proficiency = db.Column(db.Integer, default=50)

class Experience(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    company = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    start_date = db.Column(db.String(50))
    end_date = db.Column(db.String(50))
    location = db.Column(db.String(100))

class Education(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    institution = db.Column(db.String(200), nullable=False)
    degree = db.Column(db.String(200), nullable=False)
    field = db.Column(db.String(200))
    start_date = db.Column(db.String(50))
    end_date = db.Column(db.String(50))
    grade = db.Column(db.String(50))
    description = db.Column(db.Text)

class Comment(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), nullable=False)
    message = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    approved = db.Column(db.Boolean, default=False)

class Rating(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)  # NEW
    email = db.Column(db.String(120), nullable=False)  # NEW
    category = db.Column(db.String(50), nullable=False)
    rating = db.Column(db.Integer, nullable=False)
    comment = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

# Routes
@app.route('/')
def index():
    projects = Project.query.order_by(Project.created_at.desc()).limit(3).all()
    skills = Skill.query.all()
    comments = Comment.query.filter_by(approved=True).order_by(Comment.created_at.desc()).limit(5).all()
    return render_template('index.html', projects=projects, skills=skills, comments=comments)

@app.route('/about')
def about():
    education = Education.query.order_by(Education.start_date.desc()).all()
    return render_template('about.html', education=education)

@app.route('/projects')
def projects():
    category = request.args.get('category', 'all')
    if category == 'all':
        projects = Project.query.order_by(Project.created_at.desc()).all()
    else:
        projects = Project.query.filter_by(category=category).order_by(Project.created_at.desc()).all()
    return render_template('projects.html', projects=projects, selected_category=category)

@app.route('/project/<int:id>')
def project_detail(id):
    project = Project.query.get_or_404(id)
    return render_template('project_detail.html', project=project)

@app.route('/skills')
def skills():
    skills = Skill.query.all()
    skills_by_category = {}
    for skill in skills:
        if skill.category not in skills_by_category:
            skills_by_category[skill.category] = []
        skills_by_category[skill.category].append(skill)
    return render_template('skills.html', skills_by_category=skills_by_category)

@app.route('/experience')
def experience():
    experiences = Experience.query.order_by(Experience.start_date.desc()).all()
    return render_template('experience.html', experiences=experiences)

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        message = request.form.get('message')
        
        if name and email and message:
            comment = Comment(name=name, email=email, message=message)
            db.session.add(comment)
            db.session.commit()
            flash('Thank you for your message! I will get back to you soon.', 'success')
            return redirect(url_for('contact'))
        else:
            flash('Please fill in all fields.', 'error')
    
    return render_template('contact.html')

@app.route('/rate', methods=['POST'])
def rate():
    name = request.form.get('name')
    email = request.form.get('email')
    category = request.form.get('category')
    rating_value = request.form.get('rating')
    comment = request.form.get('comment', '')
    
    # Validate all required fields
    if name and email and category and rating_value:
        rating = Rating(
            name=name,
            email=email,
            category=category, 
            rating=int(rating_value), 
            comment=comment
        )
        db.session.add(rating)
        db.session.commit()
        flash('Thank you for your rating!', 'success')
    else:
        flash('Please fill in all required fields.', 'error')
    
    return redirect(url_for('index'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        # Simple hardcoded authentication
        if username == ADMIN_USERNAME and password == ADMIN_PASSWORD:
            session['logged_in'] = True
            session['is_admin'] = True
            session['username'] = username
            flash('Logged in successfully!', 'success')
            return redirect(url_for('index'))
        else:
            flash('Invalid username or password', 'error')
    
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.clear()
    flash('Logged out successfully', 'success')
    return redirect(url_for('index'))

@app.route('/admin')
def admin_dashboard():
    if not session.get('is_admin'):
        flash('Access denied. Admin privileges required.', 'error')
        return redirect(url_for('login'))
    
    comments = Comment.query.order_by(Comment.created_at.desc()).all()
    ratings = Rating.query.order_by(Rating.created_at.desc()).all()
    
    return render_template('admin_dashboard.html', comments=comments, ratings=ratings)

@app.route('/admin/approve_comment/<int:id>')
def approve_comment(id):
    if not session.get('is_admin'):
        return redirect(url_for('login'))
    
    comment = Comment.query.get_or_404(id)
    comment.approved = not comment.approved
    db.session.commit()
    flash('Comment status updated', 'success')
    return redirect(url_for('admin_dashboard'))

@app.route('/admin/delete_comment/<int:id>')
def delete_comment(id):
    if not session.get('is_admin'):
        return redirect(url_for('login'))
    
    comment = Comment.query.get_or_404(id)
    db.session.delete(comment)
    db.session.commit()
    flash('Comment deleted', 'success')
    return redirect(url_for('admin_dashboard'))

def init_db():
    with app.app_context():
        db.create_all()
        
        # Add sample data from CV
        if Project.query.count() == 0:
            projects_data = [
                {
                    'title': 'Carbon Accounting & Management Application',
                    'description': 'Developing a full-stack MVP application for carbon accounting and management, enabling organizations to measure, monitor, and reduce greenhouse gas (GHG) emissions. Designed data models and schemas for emission tracking, baseline computation, and sustainability reporting.',
                    'tech_stack': 'Python (FastAPI), React, PostgreSQL, REST APIs',
                    'start_date': 'Ongoing',
                    'end_date': 'Present',
                    'category': 'Data Science'
                },
                {
                    'title': 'NBA Trade Analysis: Luka Dončić Trade Study',
                    'description': 'Fetched and structured player performance data using NBA API integrated with Python & SQL. Used Pandas, NumPy, and Matplotlib to analyse trade impact and visualize performance shifts. Authored a comprehensive report on short- and long-term implications of the trade.',
                    'tech_stack': 'Python, NBA API, SQL, Pandas, NumPy, Matplotlib',
                    'start_date': 'April 2025',
                    'end_date': 'July 2025',
                    'category': 'Data Analysis'
                },
                {
                    'title': 'Generative AI in Creative Industries Research',
                    'description': 'Extracted and cleaned datasets from Nexis (news articles on deepfakes, AI-generated content, etc.). Performed text analysis using Voyant Tools to identify key trends, themes, and implications. Created a detailed report outlining the impact of AI on creative and cultural sectors.',
                    'tech_stack': 'Python, Nexis, Voyant Tools, Data Analysis',
                    'start_date': 'May 2024',
                    'end_date': 'Aug 2024',
                    'category': 'Research'
                }
            ]
            
            for proj in projects_data:
                project = Project(**proj)
                db.session.add(project)
        
        if Skill.query.count() == 0:
            skills_data = [
                {'name': 'Python', 'category': 'Languages', 'proficiency': 90},
                {'name': 'SQL', 'category': 'Languages', 'proficiency': 85},
                {'name': 'JavaScript', 'category': 'Languages', 'proficiency': 75},
                {'name': 'Pandas', 'category': 'Libraries', 'proficiency': 85},
                {'name': 'NumPy', 'category': 'Libraries', 'proficiency': 80},
                {'name': 'Matplotlib', 'category': 'Libraries', 'proficiency': 75},
                {'name': 'Power BI', 'category': 'Tools', 'proficiency': 80},
                {'name': 'Excel', 'category': 'Tools', 'proficiency': 85},
                {'name': 'Statistical Analysis', 'category': 'Data Analysis', 'proficiency': 85},
                {'name': 'Data Cleaning', 'category': 'Data Analysis', 'proficiency': 90},
                {'name': 'Data Visualization', 'category': 'Data Analysis', 'proficiency': 85},
            ]
            
            for skill in skills_data:
                s = Skill(**skill)
                db.session.add(s)
        
        if Experience.query.count() == 0:
            experiences_data = [
                {
                    'title': 'Cybersecurity Intern',
                    'company': 'Digital Quotient (via ISAC)',
                    'description': 'Gaining practical skills in penetration testing, vulnerability assessment, and ethical hacking',
                    'start_date': 'Jan 2025',
                    'end_date': 'July 2025',
                    'location': 'Remote'
                },
                {
                    'title': 'Research Assistant - Generative AI in Creative Industries',
                    'company': 'Cardiff University',
                    'description': 'Extracted and cleaned datasets from Nexis, performed text analysis using Voyant Tools, created detailed reports on AI impact',
                    'start_date': 'May 2024',
                    'end_date': 'Aug 2024',
                    'location': 'Cardiff, Wales'
                },
                {
                    'title': 'Market Research Intern - AI & Data Privacy',
                    'company': 'Yukthe Ltd.',
                    'description': 'Conducted market landscape and competitor analysis for AI-based data privacy tools. Identified emerging trends and created knowledge briefs.',
                    'start_date': 'Jun 2023',
                    'end_date': 'Sep 2023',
                    'location': 'Remote'
                }
            ]
            
            for exp in experiences_data:
                e = Experience(**exp)
                db.session.add(e)
        
        if Education.query.count() == 0:
            education_data = [
                {
                    'institution': 'Cardiff University',
                    'degree': 'MSc in Computing',
                    'field': 'Computer Science',
                    'start_date': 'Sep 2025',
                    'end_date': 'Present',
                    'grade': 'Ongoing',
                    'description': 'Advanced studies in computing, data science, and software development'
                },
                {
                    'institution': 'Cardiff University',
                    'degree': 'BA in Journalism and Communications',
                    'field': 'Media and Communications',
                    'start_date': 'Sep 2022',
                    'end_date': 'June 2025',
                    'grade': 'Second Class Honours Division Two (2:2)',
                    'description': 'Relevant Courses: Media Research, Data Journalism'
                }
            ]
            
            for edu in education_data:
                e = Education(**edu)
                db.session.add(e)
        
        db.session.commit()

if __name__ == '__main__':
    init_db()
    app.run(debug=True)