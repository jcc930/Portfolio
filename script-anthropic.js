document.addEventListener('DOMContentLoaded', function() {
  // Smooth scroll for anchor links
  document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function(e) {
      const href = this.getAttribute('href');
      if (href === '#') return;
      
      e.preventDefault();
      const target = document.querySelector(href);
      
      if (target) {
        target.scrollIntoView({
          behavior: 'smooth',
          block: 'start'
        });
      }
    });
  });

  // Add subtle parallax effect to hero
  window.addEventListener('scroll', function() {
    const scrolled = window.scrollY;
    const hero = document.querySelector('.hero-section');
    if (hero && scrolled < window.innerHeight) {
      const heroTitle = hero.querySelector('.hero-title');
      if (heroTitle) {
        heroTitle.style.transform = `translateY(${scrolled * 0.3}px)`;
        heroTitle.style.opacity = Math.max(0.3, 1 - scrolled / 500);
      }
    }
  });

  // Add hover effects to release cards
  document.querySelectorAll('.release-card').forEach(card => {
    card.addEventListener('mouseenter', function() {
      this.style.transform = 'translateY(-4px)';
      this.style.transition = 'transform 0.3s ease';
    });
    
    card.addEventListener('mouseleave', function() {
      this.style.transform = 'translateY(0)';
    });
  });

  // Add animation to philosophy items on scroll
  const philosophyObserver = new IntersectionObserver(function(entries) {
    entries.forEach((entry, index) => {
      if (entry.isIntersecting) {
        setTimeout(() => {
          entry.target.style.opacity = '1';
          entry.target.style.transform = 'translateY(0)';
        }, index * 100);
        philosophyObserver.unobserve(entry.target);
      }
    });
  }, {
    threshold: 0.1
  });

  document.querySelectorAll('.philosophy-item').forEach(item => {
    item.style.opacity = '0';
    item.style.transform = 'translateY(20px)';
    item.style.transition = 'opacity 0.5s ease, transform 0.5s ease';
    philosophyObserver.observe(item);
  });

  // Add animation to release cards on scroll
  const releaseObserver = new IntersectionObserver(function(entries) {
    entries.forEach((entry, index) => {
      if (entry.isIntersecting) {
        setTimeout(() => {
          entry.target.style.opacity = '1';
          entry.target.style.transform = 'translateY(0)';
        }, index * 150);
        releaseObserver.unobserve(entry.target);
      }
    });
  }, {
    threshold: 0.1
  });

  document.querySelectorAll('.release-card').forEach(card => {
    card.style.opacity = '0';
    card.style.transform = 'translateY(30px)';
    card.style.transition = 'opacity 0.6s ease, transform 0.6s ease';
    releaseObserver.observe(card);
  });

  // Project section hover effect
  const projectSection = document.querySelector('.project-section');
  if (projectSection) {
    projectSection.addEventListener('mouseenter', function() {
      const glasswingSvg = this.querySelector('.glasswing-svg');
      if (glasswingSvg) {
        glasswingSvg.style.transform = 'scale(1.05)';
        glasswingSvg.style.transition = 'transform 0.6s ease';
      }
    });
    
    projectSection.addEventListener('mouseleave', function() {
      const glasswingSvg = this.querySelector('.glasswing-svg');
      if (glasswingSvg) {
        glasswingSvg.style.transform = 'scale(1)';
      }
    });
  }

  // Project section scroll animation
  const projectObserver = new IntersectionObserver(function(entries) {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        const projectContent = entry.target.querySelector('.project-content');
        const glasswingSvg = entry.target.querySelector('.glasswing-svg');
        
        if (projectContent) {
          projectContent.style.opacity = '0';
          projectContent.style.transform = 'translateY(30px)';
          projectContent.style.transition = 'opacity 0.8s ease, transform 0.8s ease';
          
          setTimeout(() => {
            projectContent.style.opacity = '1';
            projectContent.style.transform = 'translateY(0)';
          }, 100);
        }
        
        if (glasswingSvg) {
          glasswingSvg.style.opacity = '0';
          glasswingSvg.style.transform = 'scale(0.8)';
          glasswingSvg.style.transition = 'opacity 1s ease, transform 1s ease';
          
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

  if (projectSection) {
    projectObserver.observe(projectSection);
  }

  // Menu button (placeholder for menu functionality)
  const menuBtn = document.querySelector('.menu-btn');
  if (menuBtn) {
    menuBtn.addEventListener('click', function() {
      console.log('Menu clicked');
    });
  }
});
