/**
 * Portfolio Website JavaScript
 * Handles navigation, smooth scrolling, and scroll animations
 */

'use strict';

// Navigation Module
const Navigation = {
    init() {
        this.menuToggle = document.getElementById('menuToggle');
        this.navLinks = document.getElementById('navLinks');
        this.attachEventListeners();
    },

    attachEventListeners() {
        // Toggle mobile menu
        if (this.menuToggle) {
            this.menuToggle.addEventListener('click', () => {
                this.toggleMenu();
            });
        }

        // Close menu when clicking on links
        if (this.navLinks) {
            this.navLinks.querySelectorAll('a').forEach(link => {
                link.addEventListener('click', () => {
                    this.closeMenu();
                });
            });
        }
    },

    toggleMenu() {
        this.navLinks.classList.toggle('active');
    },

    closeMenu() {
        this.navLinks.classList.remove('active');
    }
};

// Smooth Scroll Module
const SmoothScroll = {
    init() {
        this.attachEventListeners();
    },

    attachEventListeners() {
        document.querySelectorAll('a[href^="#"]').forEach(anchor => {
            anchor.addEventListener('click', function(e) {
                e.preventDefault();
                const target = document.querySelector(this.getAttribute('href'));
                
                if (target) {
                    target.scrollIntoView({
                        behavior: 'smooth',
                        block: 'start'
                    });
                }
            });
        });
    }
};

// Scroll Animations Module
const ScrollAnimations = {
    init() {
        this.createObserver();
        this.observeElements();
    },

    createObserver() {
        const options = {
            threshold: 0.1,
            rootMargin: '0px 0px -50px 0px'
        };

        this.observer = new IntersectionObserver((entries) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    entry.target.classList.add('visible');
                }
            });
        }, options);
    },

    observeElements() {
        document.querySelectorAll('.fade-in').forEach(element => {
            this.observer.observe(element);
        });
    }
};

// Initialize all modules when DOM is ready
document.addEventListener('DOMContentLoaded', () => {
    Navigation.init();
    SmoothScroll.init();
    ScrollAnimations.init();
});