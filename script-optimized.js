document.addEventListener('DOMContentLoaded', function() {
  const prefersReducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  initSmoothScroll();
  initHeroParallax();
  initReleaseCards();
  initProjectSection();
  initPhilosophyItems();
  initScrollAnimations();
  initHeaderScroll();

  function initSmoothScroll() {
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
      anchor.addEventListener('click', function(e) {
        const href = this.getAttribute('href');
        if (href === '#') return;
        
        e.preventDefault();
        const target = document.querySelector(href);
        
        if (target) {
          target.scrollIntoView({
            behavior: prefersReducedMotion ? 'auto' : 'smooth',
            block: 'start'
          });
        }
      });
    });
  }

  function initHeroParallax() {
    if (prefersReducedMotion) return;

    const hero = document.querySelector('.hero-section');
    if (!hero) return;

    window.addEventListener('scroll', throttle(() => {
      const scrolled = window.scrollY;
      if (scrolled < window.innerHeight) {
        const heroTitle = hero.querySelector('.hero-title');
        if (heroTitle) {
          heroTitle.style.transform = `translateY(${scrolled * 0.3}px)`;
          heroTitle.style.opacity = Math.max(0.3, 1 - scrolled / 500);
        }
      }
    }, 16));
  }

  function initReleaseCards() {
    const cards = document.querySelectorAll('.release-card');
    
    cards.forEach(card => {
      card.addEventListener('mouseenter', function() {
        if (!prefersReducedMotion) {
          this.style.transform = 'translateY(-4px)';
        }
      });
      
      card.addEventListener('mouseleave', function() {
        this.style.transform = 'translateY(0)';
      });
    });
  }

  function initProjectSection() {
    const projectSection = document.querySelector('.project-section');
    if (!projectSection) return;

    projectSection.addEventListener('mouseenter', function() {
      const glasswingSvg = this.querySelector('.glasswing-svg');
      if (glasswingSvg && !prefersReducedMotion) {
        glasswingSvg.style.transform = 'scale(1.05)';
      }
    });
    
    projectSection.addEventListener('mouseleave', function() {
      const glasswingSvg = this.querySelector('.glasswing-svg');
      if (glasswingSvg) {
        glasswingSvg.style.transform = 'scale(1)';
      }
    });
  }

  function initPhilosophyItems() {
    const items = document.querySelectorAll('.philosophy-item');
    
    const observer = new IntersectionObserver(function(entries) {
      entries.forEach((entry, index) => {
        if (entry.isIntersecting) {
          if (!prefersReducedMotion) {
            setTimeout(() => {
              entry.target.style.opacity = '1';
              entry.target.style.transform = 'translateY(0)';
            }, index * 100);
          } else {
            entry.target.style.opacity = '1';
            entry.target.style.transform = 'translateY(0)';
          }
          observer.unobserve(entry.target);
        }
      });
    }, {
      threshold: 0.1
    });

    items.forEach(item => {
      item.style.opacity = '0';
      item.style.transform = 'translateY(20px)';
      item.style.transition = prefersReducedMotion 
        ? 'opacity 0.01ms ease, transform 0.01ms ease' 
        : 'opacity 0.5s ease, transform 0.5s ease';
      observer.observe(item);
    });
  }

  function initScrollAnimations() {
    const releaseCards = document.querySelectorAll('.release-card');
    const projectSection = document.querySelector('.project-section');

    const releaseObserver = new IntersectionObserver(function(entries) {
      entries.forEach((entry, index) => {
        if (entry.isIntersecting) {
          if (!prefersReducedMotion) {
            setTimeout(() => {
              entry.target.style.opacity = '1';
              entry.target.style.transform = 'translateY(0)';
            }, index * 150);
          } else {
            entry.target.style.opacity = '1';
            entry.target.style.transform = 'translateY(0)';
          }
          releaseObserver.unobserve(entry.target);
        }
      });
    }, {
      threshold: 0.1
    });

    releaseCards.forEach(card => {
      card.style.opacity = '0';
      card.style.transform = 'translateY(30px)';
      card.style.transition = prefersReducedMotion 
        ? 'opacity 0.01ms ease, transform 0.01ms ease' 
        : 'opacity 0.6s ease, transform 0.6s ease';
      releaseObserver.observe(card);
    });

    if (projectSection) {
      const projectObserver = new IntersectionObserver(function(entries) {
        entries.forEach(entry => {
          if (entry.isIntersecting) {
            const projectContent = entry.target.querySelector('.project-content');
            const glasswingSvg = entry.target.querySelector('.glasswing-svg');
            
            if (projectContent) {
              projectContent.style.opacity = '0';
              projectContent.style.transform = 'translateY(30px)';
              projectContent.style.transition = prefersReducedMotion 
                ? 'opacity 0.01ms ease, transform 0.01ms ease' 
                : 'opacity 0.8s ease, transform 0.8s ease';
              
              setTimeout(() => {
                projectContent.style.opacity = '1';
                projectContent.style.transform = 'translateY(0)';
              }, 100);
            }
            
            if (glasswingSvg) {
              glasswingSvg.style.opacity = '0';
              glasswingSvg.style.transform = 'scale(0.8)';
              glasswingSvg.style.transition = prefersReducedMotion 
                ? 'opacity 0.01ms ease, transform 0.01ms ease' 
                : 'opacity 1s ease, transform 1s ease';
              
              setTimeout(() => {
                glasswingSvg.style.opacity = '1';
                glasswingSvg.style.transform = 'scale(1)';
              }, 300);
            }
            
            projectObserver.unobserve(entry.target);
          }
        });
      }, {
        threshold: 0.1
      });

      projectObserver.observe(projectSection);
    }
  }

  function initHeaderScroll() {
    const header = document.querySelector('.site-header');
    if (!header) return;

    let lastScrollY = window.scrollY;
    let ticking = false;

    window.addEventListener('scroll', () => {
      if (!ticking) {
        window.requestAnimationFrame(() => {
          const currentScrollY = window.scrollY;
          
          if (currentScrollY > 50) {
            header.style.backgroundColor = 'rgba(240, 235, 224, 0.95)';
            header.style.backdropFilter = 'blur(10px)';
          } else {
            header.style.backgroundColor = 'transparent';
            header.style.backdropFilter = 'none';
          }
          
          lastScrollY = currentScrollY;
          ticking = false;
        });
        ticking = true;
      }
    });
  }

  function throttle(func, limit) {
    let inThrottle;
    return function() {
      const args = arguments;
      const context = this;
      if (!inThrottle) {
        func.apply(context, args);
        inThrottle = true;
        setTimeout(() => inThrottle = false, limit);
      }
    };
  }

  const menuBtn = document.querySelector('.menu-btn');
  if (menuBtn) {
    menuBtn.addEventListener('click', function() {
      console.log('Menu button clicked - placeholder for menu functionality');
    });
  }
});
