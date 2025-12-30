# Complete Setup Guide for CMT120 Coursework 2

## Quick Start Guide

### Step 1: Download and Extract Files
1. Download all the files to a folder on your computer
2. Organize them in the following structure:

```
your_project_folder/
│
├── app.py
├── wsgi.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── about.html
│   ├── projects.html
│   ├── project_detail.html
│   ├── skills.html
│   ├── experience.html
│   ├── contact.html
│   ├── login.html
│   ├── register.html
│   └── admin_dashboard.html
│
└── static/
    ├── css/
    │   └── style.css
    └── js/
        └── script.js
```

### Step 2: Install Python and Dependencies

1. **Check Python Installation**:
```bash
python --version
# or
python3 --version
```
You need Python 3.8 or higher.

2. **Create Virtual Environment**:
```bash
# Navigate to your project folder
cd path/to/your_project_folder

# Create virtual environment
python -m venv venv
```

3. **Activate Virtual Environment**:
```bash
# Windows:
venv\Scripts\activate

# Mac/Linux:
source venv/bin/activate
```

You should see `(venv)` at the start of your command line.

4. **Install Dependencies**:
```bash
pip install -r requirements.txt
```

### Step 3: Run the Application Locally

1. **Start the Flask Application**:
```bash
python app.py
```

2. **Access the Website**:
- Open your web browser
- Go to: http://127.0.0.1:5000
- You should see the homepage of your portfolio

3. **Test Admin Features**:
- Click "Login" in the navigation
- Use credentials: username: `admin`, password: `admin123`
- Access the Admin Dashboard to manage comments and ratings

### Step 4: Customize Your Content

Before submitting, you should customize the content in `app.py`:

1. Open `app.py` in a text editor
2. Find the `init_db()` function
3. Update the sample data with your own information:
   - Projects
   - Skills
   - Experience
   - Education

### Step 5: Test All Features

Make sure to test:
- [ ] All pages load correctly
- [ ] Navigation works
- [ ] Contact form submission
- [ ] Rating system
- [ ] User registration
- [ ] Admin login
- [ ] Comment moderation
- [ ] Project filtering
- [ ] Responsive design (resize browser window)

## GitLab Setup

### Step 1: Create Repository on Cardiff GitLab

1. Go to https://git.cardiff.ac.uk/
2. Sign in with your Cardiff credentials
3. Click "New Project"
4. Name it: `YOUR_USERNAME_cmt120_cw2` (e.g., c1234567_cmt120_cw2)
5. Set visibility to "Private"
6. Click "Create Project"

### Step 2: Initialize Git and Push Code

```bash
# In your project folder
git init
git add .
git commit -m "Initial commit - CMT120 Portfolio Website"

# Add remote (replace with your actual GitLab URL)
git remote add origin https://git.cardiff.ac.uk/YOUR_USERNAME/YOUR_USERNAME_cmt120_cw2.git

# Push to GitLab
git push -u origin master
```

### Step 3: Share Repository with Lecturers

1. Go to your repository on GitLab
2. Click "Project Information" → "Members"
3. Add members:
   - **Jandson Santos Ribeiro Santos** (username: `scmjs8`) - Role: Maintainer
   - **Federico Liberatore** (username: `scmfl2`) - Role: Maintainer
4. Click "Invite"

## OpenShift Deployment

### Prerequisites
- Access to COMSC OpenShift server
- OpenShift CLI (`oc`) installed on your computer
- Your code pushed to GitLab

### Step 1: Login to OpenShift

```bash
# Login to OpenShift (you'll get this command from OpenShift web console)
oc login https://openshift.server.url --token=YOUR_TOKEN
```

### Step 2: Create New Application

```bash
# Create new Python application from your GitLab repository
oc new-app python~https://git.cardiff.ac.uk/YOUR_USERNAME/YOUR_USERNAME_cmt120_cw2.git --name=portfolio

# Wait for the build to complete
oc logs -f bc/portfolio
```

### Step 3: Expose the Service

```bash
# Create a route to access your application
oc expose svc/portfolio
```

### Step 4: Get Your URL

```bash
# Get the URL of your deployed application
oc get routes
```

This will show you the URL where your application is accessible.

### Step 5: Update README.md

1. Copy your OpenShift URL
2. Open README.md
3. Update the "OpenShift Deployment URL" section with your actual URL
4. Commit and push the change:
```bash
git add README.md
git commit -m "Add OpenShift deployment URL"
git push
```

### Troubleshooting OpenShift

If the deployment fails:

```bash
# Check pod status
oc get pods

# View logs
oc logs [pod-name]

# Check build status
oc get builds

# Restart deployment
oc rollout restart dc/portfolio
```

## Creating Video Demo

### Recording Tips

1. **Preparation**:
   - Test your website thoroughly before recording
   - Prepare a script of what you'll demonstrate
   - Close unnecessary applications
   - Clear browser cache and history

2. **What to Show** (keep under 3 minutes):
   - Homepage with your information
   - Navigate through all main pages (About, Projects, Skills, Experience, Contact)
   - Show dynamic features:
     * Submit a contact form
     * Use the rating system
     * Filter projects by category
     * Login as admin
     * Moderate a comment
   - **If deployed on OpenShift**: Show the URL in the browser address bar

3. **Recording Tools**:
   - **Windows**: Xbox Game Bar (Win + G) or OBS Studio
   - **Mac**: QuickTime Player (File → New Screen Recording)
   - **Cross-platform**: OBS Studio (free)

4. **Export Settings**:
   - Format: MP4
   - Resolution: 1920x1080 (Full HD) or 1280x720 (HD)
   - Frame rate: 30 FPS
   - Keep file size under 100MB if possible

### Video Structure Example

```
0:00-0:15  Introduction: "This is my portfolio website for CMT120..."
0:15-0:45  Homepage tour: Skills, projects preview, comments
0:45-1:15  Projects page: Filter functionality, project details
1:15-1:45  Contact & Rating: Submit form, use star rating
1:45-2:15  Admin features: Login, moderate comments
2:15-2:45  Responsive design: Show mobile view
2:45-3:00  Conclusion: OpenShift URL, thank you
```

## Writing the Report

### Report Structure (800 words ± 10%)

**Front Page:**
- Your student number
- OpenShift URL (if deployed)

**Main Content (Choose TWO from Security, Quality, OR Usability):**

#### Example: Security
- **Example 1: Password Hashing**
  - Explain why you never store plain passwords
  - Show code using Werkzeug's `generate_password_hash`
  - Discuss benefits and security implications
  - Reference industry best practices

- **Example 2: SQL Injection Prevention**
  - Explain the risk of SQL injection
  - Show how SQLAlchemy ORM prevents it
  - Compare with raw SQL queries
  - Provide code examples

#### Example: Usability
- **Example 1: Responsive Design**
  - Explain importance of mobile compatibility
  - Show CSS media queries implementation
  - Discuss user experience across devices
  - Include screenshots

- **Example 2: Form Validation**
  - Explain importance of immediate feedback
  - Show client-side and server-side validation
  - Discuss user experience improvements
  - Provide code examples

#### Example: Quality
- **Example 1: Code Organization**
  - Explain MVC pattern in Flask
  - Show separation of concerns
  - Discuss maintainability benefits
  - Provide structure examples

- **Example 2: Error Handling**
  - Explain importance of graceful failures
  - Show try-catch blocks and flash messages
  - Discuss user experience during errors
  - Provide code examples

**Appendix A: Advanced Functionality**
- List all advanced features implemented
- User authentication system
- Admin dashboard
- Rating system
- Comment moderation
- Dynamic filtering
- Session management

**Appendix B: Screenshots**
- Include screenshots of ALL pages:
  * Homepage
  * About
  * Projects (with filtering)
  * Project Detail
  * Skills
  * Experience
  * Contact
  * Login
  * Admin Dashboard
  * Mobile views (optional but recommended)

### Report Writing Tips

1. **Be Critical**: Don't just describe, analyze why you made choices
2. **Use Technical Terms**: Show your understanding of concepts
3. **Reference Best Practices**: Cite web development standards (e.g., OWASP for security)
4. **Be Specific**: Use actual code snippets and examples from your project
5. **Stay Focused**: Each example should thoroughly cover ONE aspect
6. **Word Count**: Aim for 720-880 words for the main content (excluding appendices)

## Submission Checklist

### Before Submitting:

- [ ] All code pushed to GitLab
- [ ] Repository shared with lecturers (scmjs8 and scmfl2 as Maintainers)
- [ ] README.md updated with correct information
- [ ] OpenShift URL added to README (if deployed)
- [ ] Video demo recorded (under 3 minutes, MP4 format)
- [ ] Video shows OpenShift deployment (if applicable)
- [ ] Report written (800 words ± 10%)
- [ ] Report includes student number and OpenShift URL on front page
- [ ] Appendix A: List of advanced functionality
- [ ] Appendix B: Screenshots of all pages
- [ ] Coversheet completed
- [ ] Online submission form filled

### What to Submit:

1. **GitLab** (due by deadline):
   - Complete source code
   - README.md with OpenShift URL
   - No changes after deadline!

2. **Learning Central**:
   - Coversheet.pdf
   - YOUR_USERNAME_demo.mp4
   - YOUR_USERNAME_report.pdf

3. **Online Form**:
   - Fill in the CMT120 CW2 Submission Details Form

## Common Issues and Solutions

### Issue: "Module not found" error
**Solution**: Make sure virtual environment is activated and dependencies installed:
```bash
pip install -r requirements.txt
```

### Issue: Database errors
**Solution**: Delete portfolio.db file and restart application to recreate database

### Issue: OpenShift build fails
**Solution**: Check that requirements.txt is correct and in root directory

### Issue: CSS/JS not loading
**Solution**: Check folder structure - static/css/style.css and static/js/script.js must exist

### Issue: Port already in use
**Solution**: Change port in app.py or kill the process using port 5000

## Getting Help

1. **Lab Sessions**: Attend help sessions in Weeks 8-12
2. **Discussion Board**: Post questions on Learning Central
3. **Lecture Q&A**: Ask questions at beginning of lectures
4. **Documentation**: 
   - Flask: https://flask.palletsprojects.com/
   - SQLAlchemy: https://docs.sqlalchemy.org/

## Final Tips

1. **Start Early**: Don't wait until the last minute
2. **Test Thoroughly**: Test every feature multiple times
3. **Keep Backups**: Commit to Git frequently
4. **Ask Questions**: Use the help available
5. **Read Instructions**: Review the coursework specification carefully
6. **Check Submission**: Verify everything is submitted correctly

Good luck with your coursework! 🚀