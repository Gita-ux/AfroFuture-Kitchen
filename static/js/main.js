/* =============================================
   AFROFUTURE KITCHEN — MAIN JS
   ============================================= */

document.addEventListener('DOMContentLoaded', () => {

  // ===== NAVBAR SCROLL =====
  const navbar = document.querySelector('.navbar');
  if (navbar) {
    const updateNav = () => {
      if (window.scrollY > 50) {
        navbar.classList.add('scrolled');
      } else {
        navbar.classList.remove('scrolled');
      }
    };
    window.addEventListener('scroll', updateNav, { passive: true });
    updateNav();
  }

  // ===== MENU HAMBURGER =====
  const hamburger = document.querySelector('.hamburger');
  const navLinks = document.querySelector('.nav-links');
  if (hamburger && navLinks) {
    hamburger.addEventListener('click', () => {
      navLinks.classList.toggle('open');
      const spans = hamburger.querySelectorAll('span');
      if (navLinks.classList.contains('open')) {
        spans[0].style.transform = 'rotate(45deg) translate(5px, 5px)';
        spans[1].style.opacity = '0';
        spans[2].style.transform = 'rotate(-45deg) translate(5px, -5px)';
      } else {
        spans.forEach(s => { s.style.transform = ''; s.style.opacity = ''; });
      }
    });

    document.addEventListener('click', (e) => {
      if (!hamburger.contains(e.target) && !navLinks.contains(e.target)) {
        navLinks.classList.remove('open');
        hamburger.querySelectorAll('span').forEach(s => { s.style.transform = ''; s.style.opacity = ''; });
      }
    });
  }

  // ===== LIEN ACTIF NAVIGATION =====
  const currentPath = window.location.pathname;
  document.querySelectorAll('.nav-links a').forEach(link => {
    if (link.getAttribute('href') === currentPath) {
      link.classList.add('active');
    }
  });

  // ===== ANIMATIONS FADE-UP AU SCROLL =====
  const observer = new IntersectionObserver((entries) => {
    entries.forEach((entry, i) => {
      if (entry.isIntersecting) {
        setTimeout(() => entry.target.classList.add('visible'), i * 80);
        observer.unobserve(entry.target);
      }
    });
  }, { threshold: 0.1, rootMargin: '0px 0px -50px 0px' });

  document.querySelectorAll('.fade-up').forEach(el => observer.observe(el));

  // ===== TOAST NOTIFICATION =====
  window.showToast = function(message, type = 'success') {
    let toast = document.querySelector('.toast');
    if (!toast) {
      toast = document.createElement('div');
      toast.className = 'toast';
      document.body.appendChild(toast);
    }
    toast.style.borderLeftColor = type === 'success' ? 'var(--teal)' : 'var(--danger)';
    toast.textContent = message;
    toast.classList.add('show');
    setTimeout(() => toast.classList.remove('show'), 4000);
  };

  // ===== FILTRES MENU (page menu) =====
  const filterBtns = document.querySelectorAll('.filter-btn');
  const platsCards = document.querySelectorAll('.plat-card[data-cat]');

  if (filterBtns.length && platsCards.length) {
    filterBtns.forEach(btn => {
      btn.addEventListener('click', () => {
        filterBtns.forEach(b => b.classList.remove('active'));
        btn.classList.add('active');

        const cat = btn.dataset.cat;
        platsCards.forEach((card, i) => {
          const match = cat === 'all' || card.dataset.cat === cat;
          card.style.transition = `opacity 0.3s ease ${i * 30}ms, transform 0.3s ease ${i * 30}ms`;
          if (match) {
            card.style.display = '';
            requestAnimationFrame(() => {
              card.style.opacity = '1';
              card.style.transform = 'translateY(0)';
            });
          } else {
            card.style.opacity = '0';
            card.style.transform = 'translateY(10px)';
            setTimeout(() => { card.style.display = 'none'; }, 300);
          }
        });
      });
    });
  }

  // ===== FORMULAIRE RÉSERVATION AJAX =====
  const reservationForm = document.getElementById('reservation-form');
  if (reservationForm) {
    reservationForm.addEventListener('submit', async (e) => {
      e.preventDefault();
      const btn = reservationForm.querySelector('button[type="submit"]');
      const originalText = btn.textContent;
      btn.textContent = 'Envoi en cours...';
      btn.disabled = true;

      // Effacer les erreurs
      reservationForm.querySelectorAll('.form-error').forEach(el => el.remove());

      try {
        const data = new FormData(reservationForm);
        const resp = await fetch(reservationForm.action, {
          method: 'POST',
          body: data,
          headers: { 'X-Requested-With': 'XMLHttpRequest' }
        });
        const result = await resp.json();

        if (result.success) {
          const successBox = document.getElementById('form-success');
          if (successBox) {
            successBox.textContent = result.message;
            successBox.classList.add('visible');
          }
          reservationForm.reset();
          showToast(result.message, 'success');
          window.scrollTo({ top: reservationForm.closest('.form-section').offsetTop - 100, behavior: 'smooth' });
        } else {
          Object.entries(result.errors).forEach(([field, errors]) => {
            const input = reservationForm.querySelector(`[name="${field}"]`);
            if (input) {
              const err = document.createElement('p');
              err.className = 'form-error';
              err.textContent = errors.join(', ');
              input.parentNode.appendChild(err);
            }
          });
          showToast('Veuillez corriger les erreurs.', 'error');
        }
      } catch (err) {
        showToast('Une erreur est survenue. Réessayez.', 'error');
      } finally {
        btn.textContent = originalText;
        btn.disabled = false;
      }
    });
  }

  // ===== FORMULAIRE CONTACT AJAX =====
  const contactForm = document.getElementById('contact-form');
  if (contactForm) {
    contactForm.addEventListener('submit', async (e) => {
      e.preventDefault();
      const btn = contactForm.querySelector('button[type="submit"]');
      btn.textContent = 'Envoi...';
      btn.disabled = true;

      contactForm.querySelectorAll('.form-error').forEach(el => el.remove());

      try {
        const data = new FormData(contactForm);
        const resp = await fetch(contactForm.action, {
          method: 'POST',
          body: data,
          headers: { 'X-Requested-With': 'XMLHttpRequest' }
        });
        const result = await resp.json();

        if (result.success) {
          showToast(result.message, 'success');
          contactForm.reset();
        } else {
          Object.entries(result.errors).forEach(([field, errors]) => {
            const input = contactForm.querySelector(`[name="${field}"]`);
            if (input) {
              const err = document.createElement('p');
              err.className = 'form-error';
              err.textContent = errors.join(', ');
              input.parentNode.appendChild(err);
            }
          });
        }
      } catch {
        showToast('Erreur lors de l\'envoi.', 'error');
      } finally {
        btn.textContent = 'Envoyer le message';
        btn.disabled = false;
      }
    });
  }

  // ===== COMPTEUR ANIMÉ (page d'accueil) =====
  const counters = document.querySelectorAll('[data-count]');
  if (counters.length) {
    const countObserver = new IntersectionObserver((entries) => {
      entries.forEach(entry => {
        if (entry.isIntersecting) {
          const el = entry.target;
          const target = parseInt(el.dataset.count);
          const duration = 1500;
          const step = target / (duration / 16);
          let current = 0;
          const timer = setInterval(() => {
            current = Math.min(current + step, target);
            el.textContent = Math.floor(current) + (el.dataset.suffix || '');
            if (current >= target) clearInterval(timer);
          }, 16);
          countObserver.unobserve(el);
        }
      });
    }, { threshold: 0.5 });
    counters.forEach(c => countObserver.observe(c));
  }

});