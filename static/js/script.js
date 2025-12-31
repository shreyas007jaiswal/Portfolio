/*
========================================================================
PORTFOLIO WEBSITE JAVASCRIPT
CMT120 - Fundamentals of Programming - Coursework 2
Handles all interactive features: mobile menu, star ratings, animations
========================================================================
*/

// ====================================================================
// WAIT FOR DOM TO LOAD
// All code runs after HTML is fully loaded
// ====================================================================
document.addEventListener('DOMContentLoaded', function() {

    // ================================================================
    // MOBILE NAVIGATION TOGGLE
    // Handles hamburger menu on mobile devices
    // ================================================================
    
    // Get references to menu elements
    const navToggle = document.getElementById('navToggle');  // Hamburger button
    const navMenu = document.getElementById('navMenu');      // Navigation menu
    
    // Only add listener if toggle button exists (may not be on all pages)
    if (navToggle) {
        navToggle.addEventListener('click', function() {
            // Toggle 'active' class to show/hide menu
            navMenu.classList.toggle('active');
        });
    }

    // ================================================================
    // CLOSE ALERT MESSAGES
    // Allows users to dismiss flash messages manually
    // ================================================================
    
    // Get all close buttons in alerts
    const closeButtons = document.querySelectorAll('.close-alert');
    
    // Add click event to each close button
    closeButtons.forEach(button => {
        button.addEventListener('click', function() {
            // Hide the parent alert when clicked
            this.parentElement.style.display = 'none';
        });
    });

    // ================================================================
    // AUTO-CLOSE FLASH MESSAGES
    // Automatically hide alerts after 5 seconds
    // ================================================================
    
    setTimeout(() => {
        // Get all alert elements
        const alerts = document.querySelectorAll('.alert');
        
        // Fade out each alert
        alerts.forEach(alert => {
            alert.style.transition = 'opacity 0.5s';  // Smooth fade
            alert.style.opacity = '0';                // Make transparent
            
            // After fade completes, hide completely
            setTimeout(() => {
                alert.style.display = 'none';
            }, 500);  // Wait 500ms for fade to complete
        });
    }, 5000);  // Wait 5 seconds before starting fade

    // ================================================================
    // STAR RATING SYSTEM
    // Interactive star rating on homepage
    // Allows users to click stars to select rating (1-5)
    // ================================================================
    
    // Get star rating container
    const starRating = document.getElementById('starRating');
    // Get hidden input that stores the actual rating value
    const ratingValue = document.getElementById('ratingValue');
    
    // Only set up if star rating exists on page (only on homepage)
    if (starRating) {
        // Get all individual star icons
        const stars = starRating.querySelectorAll('i');
        
        // ============================================================
        // STAR CLICK HANDLER
        // Sets rating when user clicks a star
        // ============================================================
        stars.forEach(star => {
            star.addEventListener('click', function() {
                // Get rating value from data attribute (1-5)
                const rating = this.getAttribute('data-rating');
                
                // Set hidden input value (submitted with form)
                ratingValue.value = rating;
                
                // Remove filled class from all stars first
                stars.forEach(s => {
                    s.classList.remove('fas', 'active');  // Remove filled
                    s.classList.add('far');                // Add outline
                });
                
                // Fill stars up to clicked star
                for (let i = 0; i < rating; i++) {
                    stars[i].classList.remove('far');      // Remove outline
                    stars[i].classList.add('fas', 'active'); // Add filled
                }
            });
            
            // ========================================================
            // STAR HOVER HANDLER
            // Preview rating when hovering over stars
            // ========================================================
            star.addEventListener('mouseenter', function() {
                // Get rating value being hovered
                const rating = this.getAttribute('data-rating');
                
                // Fill stars up to hovered star
                stars.forEach((s, index) => {
                    if (index < rating) {
                        s.classList.remove('far');   // Remove outline
                        s.classList.add('fas');      // Add filled
                    } else {
                        s.classList.remove('fas');   // Remove filled
                        s.classList.add('far');      // Add outline
                    }
                });
            });
        });
        
        // ============================================================
        // STAR RATING MOUSE LEAVE HANDLER
        // Restore selected rating when mouse leaves star area
        // ============================================================
        starRating.addEventListener('mouseleave', function() {
            // Get currently selected rating
            const currentRating = ratingValue.value;
            
            // Restore stars to match selected rating
            stars.forEach((s, index) => {
                if (currentRating && index < currentRating) {
                    // Fill selected stars
                    s.classList.remove('far');
                    s.classList.add('fas', 'active');
                } else {
                    // Unfill unselected stars
                    s.classList.remove('fas', 'active');
                    s.classList.add('far');
                }
            });
        });
    }

    // ================================================================
    // ANIMATE SKILL BARS ON SCROLL
    // Progress bars animate when scrolled into view
    // ================================================================
    
    // Get all skill progress bars
    const skillBars = document.querySelectorAll('.skill-progress');
    
    // Function to check if element is in viewport and animate
    const animateSkillBars = () => {
        skillBars.forEach(bar => {
            // Get position of bar relative to viewport
            const barPosition = bar.getBoundingClientRect().top;
            // Calculate trigger point (1.3 = 130% down the screen)
            const screenPosition = window.innerHeight / 1.3;
            
            // If bar is in view
            if (barPosition < screenPosition) {
                // Get proficiency value from data attribute
                const proficiency = bar.getAttribute('data-proficiency');
                
                // Animate bar to proficiency width
                if (proficiency) {
                    bar.style.width = proficiency + '%';
                }
            }
        });
    };

    // Run animation check immediately on page load
    animateSkillBars();
    
    // Run animation check on scroll
    window.addEventListener('scroll', animateSkillBars);

    // ================================================================
    // SMOOTH SCROLL FOR ANCHOR LINKS
    // Makes clicking anchor links scroll smoothly instead of jumping
    // ================================================================
    
    // Get all links that start with #
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            e.preventDefault();  // Prevent default jump behavior
            
            // Get target element from href
            const target = document.querySelector(this.getAttribute('href'));
            
            // If target exists, scroll to it smoothly
            if (target) {
                target.scrollIntoView({
                    behavior: 'smooth',  // Smooth animation
                    block: 'start'       // Align to top
                });
            }
        });
    });

    // ================================================================
    // FORM VALIDATION
    // Client-side validation for all forms
    // Checks required fields before submission
    // ================================================================
    
    // Get all forms on the page
    const forms = document.querySelectorAll('form');
    
    forms.forEach(form => {
        form.addEventListener('submit', function(e) {
            // Get all required fields in this form
            const requiredFields = form.querySelectorAll('[required]');
            let isValid = true;  // Assume valid until proven otherwise
            
            // Check each required field
            requiredFields.forEach(field => {
                // If field is empty (trim removes whitespace)
                if (!field.value.trim()) {
                    isValid = false;  // Mark form as invalid
                    // Highlight field with red border
                    field.style.borderColor = 'var(--error-color)';
                } else {
                    // Field is valid, use normal border
                    field.style.borderColor = 'var(--border-color)';
                }
            });
            
            // If form is invalid
            if (!isValid) {
                e.preventDefault();  // Stop form submission
                alert('Please fill in all required fields.');
            }
        });
    });

    // ================================================================
    // ADD LOADING STATE TO SUBMIT BUTTONS
    // Shows "Processing..." when form is submitted
    // Prevents double-submission
    // ================================================================
    
    forms.forEach(form => {
        form.addEventListener('submit', function() {
            // Get submit button in this form
            const submitBtn = form.querySelector('button[type="submit"]');
            
            if (submitBtn) {
                // Disable button to prevent double-clicks
                submitBtn.disabled = true;
                
                // Change button text to show processing
                submitBtn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Processing...';
            }
        });
    });

}); // End of DOMContentLoaded

/*
========================================================================
NOTES ON JAVASCRIPT FUNCTIONALITY:

1. Mobile Menu Toggle:
   - Adds/removes 'active' class to show/hide navigation on mobile
   - Works with CSS media queries for responsive design

2. Alert Management:
   - Manual close: Click X button to dismiss
   - Auto-close: Fade out after 5 seconds
   - Smooth animations using CSS transitions

3. Star Rating:
   - Click star to select rating (1-5)
   - Hover to preview rating
   - Stores value in hidden input for form submission
   - Visual feedback with filled/outline stars

4. Skill Bar Animation:
   - Bars animate to their width when scrolled into view
   - Uses data-proficiency attribute for target width
   - Smooth CSS transition (defined in style.css)

5. Form Validation:
   - Client-side validation before submission
   - Visual feedback (red border) for invalid fields
   - Alert message if validation fails
   - Loading state prevents double-submission

6. Smooth Scrolling:
   - Anchor links scroll smoothly instead of jumping
   - Better user experience for in-page navigation

All functions use vanilla JavaScript (no jQuery or other libraries)
Compatible with modern browsers (Chrome, Firefox, Safari, Edge)
========================================================================
*/