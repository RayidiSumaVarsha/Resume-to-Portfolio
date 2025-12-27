
```javascript
document.addEventListener('DOMContentLoaded', () => {
    const header = document.querySelector('header');
    const hamburger = document.querySelector('.hamburger');
    const navMenu = document.querySelector('nav ul');

    // Sticky Header & Hamburger Menu Functionality
    const stickyNav = () => {
        if (window.scrollY >= 100) {
            header.classList.add('sticky');
        } else {
            header.classList.remove('sticky');
        }
    };

    const toggleMenu = () => {
        hamburger.classList.toggle('active');
        navMenu.classList.toggle('active');
    };

    hamburger.addEventListener('click', toggleMenu);
    window.addEventListener('scroll', stickyNav);

    // Close menu when a link is clicked
    navMenu.querySelectorAll('a').forEach(link => {
        link.addEventListener('click', () => {
            navMenu.classList.remove('active');
            hamburger.classList.remove('active');
        });
    });

    // Smooth Scrolling for internal links
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            e.preventDefault();
            const targetId = this.getAttribute('href');
            const targetElement = document.querySelector(targetId);
            if (targetElement) {
                targetElement.scrollIntoView({
                    behavior: 'smooth'
                });
            }
        });
    });

    // Simple form submission handling (can be replaced with actual backend)
    const contactForm = document.getElementById('contactForm');
    if (contactForm) {
        contactForm.addEventListener('submit', (e) => {
            e.preventDefault();
            alert('Message sent! Thank you for reaching out.');
            contactForm.reset();
            // In a real application, you would send this data to a server here.
        });
    }

    // Animation on Scroll Triggering
    const observerOptions = {
        root: null, // relative to document viewport
        threshold: 0.1 // trigger when 10% of the element is visible
    };

    const observerCallback = (entries, observer) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.style.animationPlayState = 'running';
                // If you want the animation to run only once, uncomment the next line
                // observer.unobserve(entry.target);
            }
        });
    };

    const observer = new IntersectionObserver(observerCallback, observerOptions);

    // Observe elements that should animate in
    document.querySelectorAll('.animated-text, .animated-subtext, .animated-btn1, .animated-btn2, .animated-card, .animated-skill, .about-content, .contact-info, .contact-form, .hero-graphics, .about-blob').forEach(element => {
        element.style.animationPlayState = 'paused'; // Ensure animations start paused
        observer.observe(element);
    });

    // Special handling for elements with staggered animations
    document.querySelectorAll('.animated-card').forEach(card => {
        card.style.animationPlayState = 'paused';
        observer.observe(card);
    });
     document.querySelectorAll('.animated-skill').forEach(skill => {
        skill.style.animationPlayState = 'paused';
        observer.observe(skill);
    });

});
```