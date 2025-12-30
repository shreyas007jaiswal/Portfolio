# Shreyas Jaiswal - Digital Portfolio

## Student Information
- **Student Number**: [Your Student Number Here]
- **Username**: [Your Cardiff Username - e.g., c1234567]
- **Module**: CMT120 - Fundamentals of Programming
- **Assessment**: Coursework 2 - Web Application Development

## Project Overview
This is a dynamic personal digital portfolio website showcasing my skills, projects, experience, and education. The website is built using Flask (Python), SQLAlchemy, HTML, CSS, and JavaScript with SQLite as the database.

## OpenShift Deployment URL
**URL**: [Insert your OpenShift URL here after deployment]

If not deployed on OpenShift yet, the application runs on localhost at: http://127.0.0.1:5000

## Features Implemented

### Dynamic Functionality
1. **User Authentication System**
   - User registration and login
   - Password hashing for security
   - Session management
   - Admin role for content moderation

2. **Interactive Contact Form**
   - Visitors can send messages
   - Messages stored in database
   - Admin can approve/disapprove comments
   - Comments displayed on homepage when approved

3. **Rating System**
   - Visitors can rate portfolio in different categories
   - Interactive star rating interface
   - Ratings stored in database for analytics
   - Admin dashboard to view all ratings

4. **Dynamic Content from Database**
   - Projects automatically loaded from database
   - Skills with proficiency levels
   - Work experience timeline
   - Education history
   - All content is database-driven

5. **Category Filtering**
   - Filter projects by category (Data Science, Data Analysis, Research)
   - Dynamic URL parameters

6. **Admin Dashboard**
   - Manage visitor comments (approve/delete)
   - View all ratings and feedback
   - Admin-only access with authentication

### Security Features
- Password hashing using Werkzeug security
- CSRF protection through Flask sessions
- Input validation on forms
- SQL injection prevention through SQLAlchemy ORM
- Session-based authentication

### Quality & Usability Features
- Responsive design (mobile, tablet, desktop)
- Clean, professional interface
- Intuitive navigation
- Interactive elements (hover effects, animations)
- Loading states and user feedback
- Form validation
- Flash messages for user actions
- Accessible color contrast
- Semantic HTML structure

## Technologies Used
- **Backend**: Python 3, Flask 3.0.0
- **Database**: SQLite with SQLAlchemy ORM
- **Frontend**: HTML5, CSS3, JavaScript (ES6+)
- **Icons**: Font Awesome 6.4.0
- **Security**: Werkzeug password hashing

## Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Local Installation

1. **Clone the repository**
```bash
git clone [your-gitlab-repository-url]
cd [repository-name]
```

2. **Create a virtual environment**
```bash
python -m venv venv

# On Windows:
venv\Scripts\activate

# On Mac/Linux:
source venv/bin/activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Run the application**
```bash
python app.py
```

5. **Access the website**
Open your browser and navigate to: http://127.0.0.1:5000

### Default Admin Credentials
- **Username**: admin
- **Password**: admin123

**IMPORTANT**: Change these credentials after first login in a production environment!

## Database Structure

The application uses SQLite with the following tables:

1. **User** - User accounts and admin access
2. **Project** - Portfolio projects with details
3. **Skill** - Technical skills with proficiency levels
4. **Experience** - Work experience entries
5. **Education** - Educational background
6. **Comment** - Visitor comments/messages
7. **Rating** - Portfolio ratings from visitors

## Project Structure
```
project/
│
├── app.py                      # Main Flask application
├── requirements.txt            # Python dependencies
├── README.md                   # This file
│
├── templates/                  # HTML templates
│   ├── base.html              # Base template with navigation
│   ├── index.html             # Homepage
│   ├── about.html             # About page
│   ├── projects.html          # Projects listing
│   ├── project_detail.html    # Individual project view
│   ├── skills.html            # Skills page
│   ├── experience.html        # Experience page
│   ├── contact.html           # Contact form
│   ├── login.html             # Login page
│   ├── register.html          # Registration page
│   └── admin_dashboard.html   # Admin dashboard
│
└── static/                     # Static files
    ├── css/
    │   └── style.css          # Main stylesheet
    └── js/
        └── script.js          # JavaScript functionality
```

## Key Features for Assessment Criteria

### Advanced Functionality
- User authentication with password hashing
- Admin dashboard for content moderation
- Interactive rating system with AJAX-like functionality
- Dynamic content filtering
- Session management
- Real-time form validation
- Database-driven dynamic pages

### Security Best Practices
- Password hashing (never storing plain text)
- CSRF protection via Flask sessions
- SQL injection prevention (SQLAlchemy ORM)
- Input validation and sanitization
- Secure session configuration
- Admin role-based access control

### Quality & Usability
- Responsive design for all devices
- Clean, professional UI/UX
- Intuitive navigation structure
- Visual feedback for user actions
- Loading states and animations
- Accessible design with proper contrast
- Semantic HTML for SEO and accessibility
- Cross-browser compatibility

## Deployment on OpenShift

### Steps for OpenShift Deployment

1. **Create OpenShift application**
```bash
oc new-app python~[your-git-repo-url] --name=portfolio
```

2. **Expose the service**
```bash
oc expose svc/portfolio
```

3. **Get your URL**
```bash
oc get routes
```

4. **Update this README with your OpenShift URL**

### Environment Variables (if needed)
```bash
oc set env dc/portfolio SECRET_KEY='your-production-secret-key'
```

## Testing the Application

### Test User Flows
1. **Visitor Flow**:
   - Browse projects
   - View skills and experience
   - Submit contact form
   - Rate the portfolio

2. **Admin Flow**:
   - Login as admin
   - View all comments
   - Approve/reject comments
   - View ratings analytics

### Test Accounts
- Admin: username: `admin`, password: `admin123`
- You can create additional user accounts via the registration page

## Future Enhancements
- Add blog functionality
- Implement search feature
- Add project images
- Create downloadable resume
- Add analytics dashboard
- Email notifications for new comments
- Social media integration

## References
- Flask Documentation: https://flask.palletsprojects.com/
- SQLAlchemy Documentation: https://docs.sqlalchemy.org/
- Font Awesome Icons: https://fontawesome.com/
- Werkzeug Security: https://werkzeug.palletsprojects.com/

## Academic Integrity Statement
This project was developed independently for CMT120 coursework. All code is original except where explicitly referenced. External resources used:
- Flask framework and documentation
- Font Awesome for icons
- Standard HTML5/CSS3/JavaScript features

## Contact
- **Email**: jaiswals4@cardiff.ac.uk
- **LinkedIn**: https://linkedin.com/in/shreyas-jaiswal

---
**Note**: Remember to update the OpenShift URL section after deploying!