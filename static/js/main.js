document.addEventListener('DOMContentLoaded', () => {
  const prefersReducedMotion = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // 1. Navbar scroll state & Back-to-top visibility
  const navbar = document.querySelector('.ag-navbar');
  const backToTopBtn = document.getElementById('agBackToTop');

  const handleScroll = () => {
    const y = window.scrollY || window.pageYOffset;
    if (navbar) navbar.classList.toggle('scrolled', y > 24);
    if (backToTopBtn) backToTopBtn.classList.toggle('visible', y > 320);
  };

  window.addEventListener('scroll', handleScroll, { passive: true });
  handleScroll();

  if (backToTopBtn) {
    backToTopBtn.addEventListener('click', () => {
      window.scrollTo({ top: 0, behavior: prefersReducedMotion ? 'auto' : 'smooth' });
    });
  }

  // 2. Animated Counters (respects reduced motion)
  const counters = document.querySelectorAll('[data-counter]');
  const animateCounter = (el) => {
    if (el.dataset.counted === 'true') return;
    el.dataset.counted = 'true';
    const target = parseInt(el.dataset.counter, 10) || 0;
    const suffix = el.dataset.suffix || '';
    if (prefersReducedMotion) {
      el.textContent = target.toLocaleString() + suffix;
      return;
    }
    const duration = 950;
    const startTime = performance.now();

    const step = (now) => {
      const progress = Math.min((now - startTime) / duration, 1);
      const eased = 1 - Math.pow(1 - progress, 3);
      const current = Math.round(target * eased);
      el.textContent = current.toLocaleString() + suffix;
      if (progress < 1) {
        requestAnimationFrame(step);
      } else {
        el.textContent = target.toLocaleString() + suffix;
      }
    };
    requestAnimationFrame(step);
  };

  if (!prefersReducedMotion && 'IntersectionObserver' in window) {
    const counterObserver = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            animateCounter(entry.target);
            counterObserver.unobserve(entry.target);
          }
        });
      },
      { threshold: 0.2 }
    );
    counters.forEach((el) => counterObserver.observe(el));

    // 3. Scroll-reveal animations
    const revealEls = document.querySelectorAll('.reveal-on-scroll');
    const revealObserver = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            entry.target.classList.add('revealed');
            revealObserver.unobserve(entry.target);
          }
        });
      },
      { threshold: 0.1 }
    );
    revealEls.forEach((el) => revealObserver.observe(el));
  } else {
    counters.forEach(animateCounter);
    document.querySelectorAll('.reveal-on-scroll').forEach((el) => el.classList.add('revealed'));
  }

  // 4. Image fallback handler for resilience
  const FALLBACK_AG_PHOTO = 'https://images.unsplash.com/photo-1483871788521-4f224a86e166?auto=format&fit=crop&w=1000&q=80';
  document.querySelectorAll('img[data-fallback]').forEach((img) => {
    img.addEventListener('error', () => {
      if (img.dataset.fallbackApplied) return;
      img.dataset.fallbackApplied = 'true';
      img.src = img.dataset.fallback || FALLBACK_AG_PHOTO;
    });
  });

  // 5. Loading button feedback on standard POST forms
  document.querySelectorAll('form[data-loading-form]').forEach((form) => {
    form.addEventListener('submit', () => {
      const btn = form.querySelector('button[type="submit"]');
      if (btn && !btn.disabled) {
        btn.dataset.originalHtml = btn.innerHTML;
        btn.disabled = true;
        btn.innerHTML = '<span class="spinner-border spinner-border-sm me-2" role="status" aria-hidden="true"></span>Processing...';
      }
    });
  });

  // 6. Lightweight toast helper
  window.showAgriToast = (message, tone = 'success') => {
    const container = document.getElementById('agToastContainer');
    if (!container) return;
    const toastEl = document.createElement('div');
    toastEl.className = `toast align-items-center border-0 shadow-sm mb-2 bg-${tone === 'danger' ? 'danger text-white' : 'success text-white'}`;
    toastEl.setAttribute('role', 'status');
    toastEl.innerHTML = `
      <div class="d-flex">
        <div class="toast-body">${message}</div>
        <button type="button" class="btn-close btn-close-white me-2 m-auto" data-bs-dismiss="toast" aria-label="Close"></button>
      </div>
    `;
    container.appendChild(toastEl);
    if (window.bootstrap?.Toast) {
      const instance = new window.bootstrap.Toast(toastEl, { delay: 4000 });
      instance.show();
      toastEl.addEventListener('hidden.bs.toast', () => toastEl.remove());
    }
  };
});
