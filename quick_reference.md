# Quick Reference - Command Cheat Sheet

## Local Development

### Setup (First Time Only)
```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### Running the Application
```bash
# Activate virtual environment first (see above)

# Run the app
python app.py

# Access in browser:
# http://127.0.0.1:5000
```

### Testing Admin Features
```
URL: http://127.0.0.1:5000/login
Username: admin
Password: admin123
```

## Git Commands

### Initial Setup
```bash
# Initialize git
git init

# Add all files
git add .

# Commit
git commit -m "Initial commit - CMT120 Portfolio"

# Add remote (replace YOUR_USERNAME)
git remote add origin https://git.cardiff.ac.uk/YOUR_USERNAME/YOUR_USERNAME_cmt120_cw2.git

# Push to GitLab
git push -u origin master
```

### Regular Updates
```bash
# Check status
git status

# Add changed files
git add .

# Commit with message
git commit -m "Your descriptive message here"

# Push to GitLab
git push
```

## OpenShift Commands

### Login
```bash
# Get token from OpenShift web console, then:
oc login https://openshift-server-url --token=YOUR_TOKEN
```

### Deployment
```bash
# Create new app (first time only)
oc new-app python~https://git.cardiff.ac.uk/YOUR_USERNAME/YOUR_USERNAME_cmt120_cw2.git --name=portfolio

# Expose service (first time only)
oc expose svc/portfolio

# Get your URL
oc get routes
```

### Monitoring & Troubleshooting
```bash
# Check pod status
oc get pods

# View logs (replace POD_NAME with actual name from 'oc get pods')
oc logs POD_NAME

# Follow logs in real-time
oc logs -f POD_NAME

# Check build status
oc get builds

# View build logs
oc logs -f bc/portfolio

# Restart deployment
oc rollout restart dc/portfolio
```

## Database Management

### Reset Database (if needed)
```bash
# Stop the application first (Ctrl+C)

# Delete the database file
# Windows:
del portfolio.db
# Mac/Linux:
rm portfolio.db

# Restart application - database will be recreated
python app.py
```

## File Structure Check
```bash
# Verify your structure looks like this:
project_folder/
├── app.py
├── wsgi.py
├── requirements.txt
├── README.md
├── .gitignore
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
└── static/
    ├── css/
    │   └── style.css
    └── js/
        └── script.js
```

## Submission Checklist

### GitLab
- [ ] Code pushed to: https://git.cardiff.ac.uk/YOUR_USERNAME/YOUR_USERNAME_cmt120_cw2
- [ ] Repository shared with `scmjs8` (Maintainer role)
- [ ] Repository shared with `scmfl2` (Maintainer role)
- [ ] README.md contains OpenShift URL (if deployed)
- [ ] No commits after deadline!

### Learning Central
- [ ] Coversheet.pdf uploaded
- [ ] YOUR_USERNAME_demo.mp4 uploaded (under 3 minutes)
- [ ] YOUR_USERNAME_report.pdf uploaded (800 words ± 10%)

### Report Contents
- [ ] Front page: Student number and OpenShift URL
- [ ] Main content: TWO examples from security/quality/usability
- [ ] Appendix A: List of advanced functionality
- [ ] Appendix B: Screenshots of all pages
- [ ] Word count: 720-880 words (main content only)

### Online Form
- [ ] CMT120 - CW 2 - Submission Details Form completed

## Common Errors & Solutions

### "Port 5000 already in use"
```bash
# Find and kill process
# Windows:
netstat -ano | findstr :5000
taskkill /PID <PID_NUMBER> /F

# Mac/Linux:
lsof -ti:5000 | xargs kill -9
```

### "Module not found"
```bash
# Make sure virtual environment is activated, then:
pip install -r requirements.txt
```

### "Database locked"
```bash
# Close all connections to database
# Stop the application (Ctrl+C)
# Wait a moment, then restart
python app.py
```

### Git push rejected
```bash
# Pull first, then push
git pull origin master
git push origin master
```

## Important URLs

- **GitLab**: https://git.cardiff.ac.uk/
- **OpenShift Web Console**: [Get from lab instructor]
- **Learning Central**: [Your module page]
- **Flask Documentation**: https://flask.palletsprojects.com/
- **Local Website**: http://127.0.0.1:5000

## Contact for Help

- **Lab Sessions**: Weeks 8-12
- **Discussion Board**: Learning Central
- **Lecture Q&A**: Beginning of lectures
- **Module Email**: [Check Learning Central]

## Pre-Submission Test

Run through this checklist before submitting:

1. [ ] Application runs without errors
2. [ ] All pages load correctly
3. [ ] Contact form works
4. [ ] Rating system works
5. [ ] Login/Registration works
6. [ ] Admin dashboard accessible
7. [ ] Comment moderation works
8. [ ] Projects filter by category
9. [ ] Responsive design on mobile
10. [ ] All features shown in video demo
11. [ ] Code pushed to GitLab
12. [ ] README.md updated with URL
13. [ ] Video recorded (under 3 minutes)
14. [ ] Report written (800 words ± 10%)
15. [ ] All files uploaded to Learning Central

## Final Reminder

**DEADLINE**: Check Learning Central for exact date and time!

**NO CHANGES** allowed to GitLab repository after the deadline!

Good luck! 🎓