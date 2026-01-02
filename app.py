"""
Portfolio Website Application
CMT120 - Fundamentals of Programming - Coursework 2
Dynamic personal portfolio with Flask, SQLite, and admin dashboard
"""

from flask import Flask, render_template, request, redirect, url_for, flash, session
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import os

# Initialize Flask application
app = Flask(__name__)

# Application configuration
app.config['SECRET_KEY'] = 'your-secret-key-here-change-in-production'  # Secret key for session encryption
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///portfolio.db'  # SQLite database file location
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False  # Disable modification tracking to save memory

# Initialize SQLAlchemy database
db = SQLAlchemy(app)

# Hardcoded admin credentials (session-based authentication)
ADMIN_USERNAME = 'admin'
ADMIN_PASSWORD = 'admin123'

# ============================================================================
# DATABASE MODELS
# ============================================================================

class Project(db.Model):
    """
    Project model - stores portfolio projects
    Each project has title, description, tech stack, dates, and category
    """
    id = db.Column(db.Integer, primary_key=True)  # Unique project ID
    title = db.Column(db.String(200), nullable=False)  # Project title
    description = db.Column(db.Text, nullable=False)  # Detailed description
    tech_stack = db.Column(db.String(300))  # Technologies used (comma-separated)
    start_date = db.Column(db.String(50))  # When project started
    end_date = db.Column(db.String(50))  # When project ended or "Present"
    category = db.Column(db.String(50))  # Category (Data Science, Research, etc.)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)  # When added to database

class Skill(db.Model):
    """
    Skill model - stores technical skills with proficiency levels
    Skills are organized by category (Languages, Tools, etc.)
    """
    id = db.Column(db.Integer, primary_key=True)  # Unique skill ID
    name = db.Column(db.String(100), nullable=False)  # Skill name (e.g., "Python")
    category = db.Column(db.String(50), nullable=False)  # Category (Languages, Tools, etc.)
    proficiency = db.Column(db.Integer, default=50)  # Proficiency level (0-100)

class Experience(db.Model):
    """
    Experience model - stores work experience entries
    Each entry includes job title, company, dates, and description
    """
    id = db.Column(db.Integer, primary_key=True)  # Unique experience ID
    title = db.Column(db.String(200), nullable=False)  # Job title
    company = db.Column(db.String(200), nullable=False)  # Company name
    description = db.Column(db.Text)  # Job responsibilities and achievements
    start_date = db.Column(db.String(50))  # Start date
    end_date = db.Column(db.String(50))  # End date or "Present"
    location = db.Column(db.String(100))  # Work location

class Education(db.Model):
    """
    Education model - stores educational background
    Includes degrees, institutions, dates, and grades
    """
    id = db.Column(db.Integer, primary_key=True)  # Unique education ID
    institution = db.Column(db.String(200), nullable=False)  # University/school name
    degree = db.Column(db.String(200), nullable=False)  # Degree name
    field = db.Column(db.String(200))  # Field of study
    start_date = db.Column(db.String(50))  # Start date
    end_date = db.Column(db.String(50))  # End date or "Present"
    grade = db.Column(db.String(50))  # Grade or classification
    description = db.Column(db.Text)  # Additional details

class Comment(db.Model):
    """
    Comment model - stores visitor comments/messages
    Comments require admin approval before appearing on site
    """
    id = db.Column(db.Integer, primary_key=True)  # Unique comment ID
    name = db.Column(db.String(100), nullable=False)  # Commenter's name
    email = db.Column(db.String(120), nullable=False)  # Commenter's email
    message = db.Column(db.Text, nullable=False)  # Comment message
    created_at = db.Column(db.DateTime, default=datetime.utcnow)  # When submitted
    approved = db.Column(db.Boolean, default=False)  # Admin approval status

class Rating(db.Model):
    """
    Rating model - stores portfolio ratings from visitors
    Includes rating (1-5 stars), category, and optional comment
    """
    id = db.Column(db.Integer, primary_key=True)  # Unique rating ID
    name = db.Column(db.String(100), nullable=False)  # Rater's name
    email = db.Column(db.String(120), nullable=False)  # Rater's email
    category = db.Column(db.String(50), nullable=False)  # Rating category (design, content, etc.)
    rating = db.Column(db.Integer, nullable=False)  # Star rating (1-5)
    comment = db.Column(db.Text)  # Optional additional comment
    created_at = db.Column(db.DateTime, default=datetime.utcnow)  # When submitted

# ============================================================================
# ROUTES - Public Pages
# ============================================================================

@app.route('/')
def index():
    """
    Homepage route
    Displays featured projects, key skills, and approved comments
    Also includes rating form for visitors
    """
    # Get latest 3 projects for featured section
    projects = Project.query.order_by(Project.created_at.desc()).limit(3).all()
    
    # Get all skills for display
    skills = Skill.query.all()
    
    # Get latest 5 approved comments only
    comments = Comment.query.filter_by(approved=True).order_by(Comment.created_at.desc()).limit(5).all()
    
    # Render homepage with data
    return render_template('index.html', projects=projects, skills=skills, comments=comments)

@app.route('/about')
def about():
    """
    About page route
    Displays personal information, education, and certifications
    """
    # Get all education entries, most recent first
    education = Education.query.order_by(Education.start_date.desc()).all()
    
    # Render about page with education data
    return render_template('about.html', education=education)

@app.route('/projects')
def projects():
    """
    Projects listing page route
    Displays all projects with optional category filtering
    URL parameter 'category' can filter by project type
    """
    # Get category from URL parameter (default to 'all')
    category = request.args.get('category', 'all')
    
    # Filter projects by category or show all
    if category == 'all':
        projects = Project.query.order_by(Project.created_at.desc()).all()
    else:
        # Filter by specific category (Data Science, Research, etc.)
        projects = Project.query.filter_by(category=category).order_by(Project.created_at.desc()).all()
    
    # Render projects page with filtered data
    return render_template('projects.html', projects=projects, selected_category=category)

@app.route('/project/<int:id>')
def project_detail(id):
    """
    Individual project detail page route
    Displays full information for a specific project
    
    Args:
        id: Project ID from URL
    """
    # Get project by ID or return 404 if not found
    project = Project.query.get_or_404(id)
    
    # Render project detail page
    return render_template('project_detail.html', project=project)

@app.route('/skills')
def skills():
    """
    Skills page route
    Displays all skills organized by category with proficiency bars
    """
    # Get all skills from database
    skills = Skill.query.all()
    
    # Organize skills by category (Languages, Tools, etc.)
    skills_by_category = {}
    for skill in skills:
        # Create category key if it doesn't exist
        if skill.category not in skills_by_category:
            skills_by_category[skill.category] = []
        # Add skill to its category
        skills_by_category[skill.category].append(skill)
    
    # Render skills page with organized data
    return render_template('skills.html', skills_by_category=skills_by_category)

@app.route('/experience')
def experience():
    """
    Experience page route
    Displays work experience in timeline format
    """
    # Get all experiences, most recent first
    experiences = Experience.query.order_by(Experience.start_date.desc()).all()
    
    # Render experience page
    return render_template('experience.html', experiences=experiences)

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    """
    Contact page route
    GET: Displays contact form and information
    POST: Processes submitted comments/messages
    """
    if request.method == 'POST':
        # Get form data from submitted form
        name = request.form.get('name')
        email = request.form.get('email')
        message = request.form.get('message')
        
        # Validate that all required fields are filled
        if name and email and message:
            # Create new comment object
            comment = Comment(name=name, email=email, message=message)
            
            # Add to database and commit
            db.session.add(comment)
            db.session.commit()
            
            # Show success message to user
            flash('Thank you for your message! I will get back to you soon.', 'success')
            
            # Redirect to contact page (clears form)
            return redirect(url_for('contact'))
        else:
            # Show error if fields are missing
            flash('Please fill in all fields.', 'error')
    
    # Render contact page (for GET requests or after validation error)
    return render_template('contact.html')

@app.route('/rate', methods=['POST'])
def rate():
    """
    Rating submission route (POST only)
    Processes portfolio rating submissions from homepage
    """
    # Get rating form data
    name = request.form.get('name')
    email = request.form.get('email')
    category = request.form.get('category')
    rating_value = request.form.get('rating')
    comment = request.form.get('comment', '')  # Optional comment
    
    # Validate all required fields are present
    if name and email and category and rating_value:
        # Create new rating object
        rating = Rating(
            name=name,
            email=email,
            category=category, 
            rating=int(rating_value),  # Convert string to integer
            comment=comment
        )
        
        # Save to database
        db.session.add(rating)
        db.session.commit()
        
        # Show success message
        flash('Thank you for your rating!', 'success')
    else:
        # Show error if validation fails
        flash('Please fill in all required fields.', 'error')
    
    # Redirect back to homepage
    return redirect(url_for('index'))

# ============================================================================
# ROUTES - Authentication
# ============================================================================

@app.route('/login', methods=['GET', 'POST'])
def login():
    """
    Login page route
    GET: Displays login form
    POST: Processes login credentials and creates session
    """
    if request.method == 'POST':
        # Get login credentials from form
        username = request.form.get('username')
        password = request.form.get('password')
        
        # Check credentials against hardcoded admin account
        if username == ADMIN_USERNAME and password == ADMIN_PASSWORD:
            # Create session variables for authenticated user
            session['logged_in'] = True
            session['is_admin'] = True
            session['username'] = username
            
            # Show success message
            flash('Logged in successfully!', 'success')
            
            # Redirect to homepage
            return redirect(url_for('index'))
        else:
            # Show error for invalid credentials
            flash('Invalid username or password', 'error')
    
    # Render login page
    return render_template('login.html')

@app.route('/logout')
def logout():
    """
    Logout route
    Clears all session data and redirects to homepage
    """
    # Clear all session variables
    session.clear()
    
    # Show logout confirmation
    flash('Logged out successfully', 'success')
    
    # Redirect to homepage
    return redirect(url_for('index'))

# ============================================================================
# ROUTES - Admin Dashboard
# ============================================================================

@app.route('/admin')
def admin_dashboard():
    """
    Admin dashboard route
    Requires admin authentication
    Displays all comments and ratings for moderation
    """
    # Check if user is logged in as admin
    if not session.get('is_admin'):
        flash('Access denied. Admin privileges required.', 'error')
        return redirect(url_for('login'))
    
    # Get all comments (approved and pending)
    comments = Comment.query.order_by(Comment.created_at.desc()).all()
    
    # Get all ratings
    ratings = Rating.query.order_by(Rating.created_at.desc()).all()
    
    # Render admin dashboard with all data
    return render_template('admin_dashboard.html', comments=comments, ratings=ratings)

@app.route('/admin/approve_comment/<int:id>')
def approve_comment(id):
    """
    Approve/unapprove comment route
    Toggles comment approval status
    
    Args:
        id: Comment ID to approve/unapprove
    """
    # Check admin authentication
    if not session.get('is_admin'):
        return redirect(url_for('login'))
    
    # Get comment by ID or 404
    comment = Comment.query.get_or_404(id)
    
    # Toggle approval status (True becomes False, False becomes True)
    comment.approved = not comment.approved
    
    # Save change to database
    db.session.commit()
    
    # Show confirmation message
    flash('Comment status updated', 'success')
    
    # Redirect back to admin dashboard
    return redirect(url_for('admin_dashboard'))

@app.route('/admin/delete_comment/<int:id>')
def delete_comment(id):
    """
    Delete comment route
    Permanently removes a comment from database
    
    Args:
        id: Comment ID to delete
    """
    # Check admin authentication
    if not session.get('is_admin'):
        return redirect(url_for('login'))
    
    # Get comment by ID or 404
    comment = Comment.query.get_or_404(id)
    
    # Delete from database
    db.session.delete(comment)
    db.session.commit()
    
    # Show confirmation message
    flash('Comment deleted', 'success')
    
    # Redirect back to admin dashboard
    return redirect(url_for('admin_dashboard'))

# ============================================================================
# DATABASE INITIALIZATION
# ============================================================================

def init_db():
    """
    Initialize database and populate with sample data
    Called when application starts
    Creates tables and adds default content from CV
    """
    with app.app_context():
        # Create all database tables
        db.create_all()
        
        # ====================================================================
        # Add sample projects if database is empty
        # ====================================================================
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
                    'start_date': '2023',
                    'end_date': '2023',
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
            
            # Add each project to database
            for proj in projects_data:
                project = Project(**proj)
                db.session.add(project)
        
        # ====================================================================
        # Add sample skills if database is empty
        # ====================================================================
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
            
            # Add each skill to database
            for skill in skills_data:
                s = Skill(**skill)
                db.session.add(s)
        
        # ====================================================================
        # Add sample experience if database is empty
        # ====================================================================
        if Experience.query.count() == 0:
            experiences_data = [
                {
                    'title': 'Cybersecurity Intern',
                    'company': 'Digital Quotient (via ISAC)',
                    'description': 'Gaining practical skills in penetration testing, vulnerability assessment, and ethical hacking',
                    'start_date': 'Jan 2025',
                    'end_date': 'Present',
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
            
            # Add each experience to database
            for exp in experiences_data:
                e = Experience(**exp)
                db.session.add(e)
        
        # ====================================================================
        # Add sample education if database is empty
        # ====================================================================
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
            
            # Add each education entry to database
            for edu in education_data:
                e = Education(**edu)
                db.session.add(e)
        
        # Commit all changes to database
        db.session.commit()

# ============================================================================
# APPLICATION ENTRY POINT
# ============================================================================

if __name__ == '__main__':
    # Initialize database with sample data
    init_db()
    
    # Run Flask development server
    # debug=True enables auto-reload and detailed error pages
    app.run(host="0.0.0.0", port=8080, debug=False)