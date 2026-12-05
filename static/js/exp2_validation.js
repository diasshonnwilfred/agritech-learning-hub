/* ==========================================================================
   EXPERIMENT 2: Client-Side JavaScript Form Validation & Persistence
   ========================================================================== */

document.addEventListener('DOMContentLoaded', () => {
  const form = document.getElementById('farmerRegistrationForm');
  if (!form) return;

  const fields = {
    farmer_name: document.getElementById('id_farmer_name'),
    email: document.getElementById('id_email'),
    phone: document.getElementById('id_phone'),
    location: document.getElementById('id_location'),
    crop_type: document.getElementById('id_crop_type'),
    land_area: document.getElementById('id_land_area'),
  };

  const feedbackBanner = document.getElementById('validationFeedbackBanner');
  const tableBody = document.getElementById('registeredFarmersTableBody');
  const totalCountBadge = document.getElementById('totalFarmersCount');
  const resetBtn = document.getElementById('resetFormBtn');

  const validators = {
    farmer_name(value) {
      const trimmed = value.trim();
      if (!trimmed) return 'Farmer name is required.';
      if (trimmed.length < 3) return 'Farmer name must be at least 3 characters long.';
      if (!/^[A-Za-z\s.'-]+$/.test(trimmed)) {
        return 'Farmer name should only contain letters, spaces, dots, hyphens, or apostrophes.';
      }
      return '';
    },
    email(value) {
      const trimmed = value.trim();
      if (!trimmed) return 'Email address is required.';
      if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(trimmed)) {
        return 'Enter a valid email address (e.g. farmer@greenvalley.org).';
      }
      return '';
    },
    phone(value) {
      const trimmed = value.trim();
      if (!trimmed) return 'Phone number is required.';
      if (!/^[+\d\s()-]+$/.test(trimmed)) {
        return 'Phone number contains invalid characters.';
      }
      const digits = trimmed.replace(/\D/g, '');
      if (digits.length < 10 || digits.length > 15) {
        return 'Phone number must contain between 10 and 15 digits.';
      }
      return '';
    },
    location(value) {
      const trimmed = value.trim();
      if (!trimmed) return 'Location (Village / District / State) is required.';
      if (trimmed.length < 2) return 'Please enter a more descriptive location.';
      return '';
    },
    crop_type(value) {
      if (!value.trim()) return 'Please select a primary crop type.';
      return '';
    },
    land_area(value) {
      const trimmed = value.trim();
      if (!trimmed) return 'Land area (in acres) is required.';
      const num = Number(trimmed);
      if (Number.isNaN(num)) return 'Land area must be a valid numeric value.';
      if (num <= 0) return 'Land area must be greater than 0 acres.';
      if (num > 100000) return 'Land area exceeds maximum realistic single-farm limit (100,000 acres).';
      return '';
    },
  };

  function setFieldState(name, errorMessage) {
    const input = fields[name];
    const errorEl = document.getElementById(`error_${name}`);
    if (!input || !errorEl) return;

    if (errorMessage) {
      input.classList.remove('is-valid');
      input.classList.add('is-invalid');
      errorEl.textContent = errorMessage;
      errorEl.style.display = 'block';
    } else {
      input.classList.remove('is-invalid');
      input.classList.add('is-valid');
      errorEl.textContent = '';
      errorEl.style.display = 'none';
    }
  }

  function validateField(name) {
    const input = fields[name];
    if (!input || !validators[name]) return true;
    const error = validators[name](input.value);
    setFieldState(name, error);
    return !error;
  }

  function showBanner(type, htmlContent) {
    if (!feedbackBanner) return;
    feedbackBanner.className = `alert alert-${type} rounded-4 shadow-sm mb-4`;
    feedbackBanner.innerHTML = htmlContent;
    feedbackBanner.classList.remove('d-none');
  }

  // Real-time validation on blur and input/change
  Object.keys(fields).forEach((name) => {
    const el = fields[name];
    if (!el) return;
    const eventName = el.tagName === 'SELECT' ? 'change' : 'input';
    el.addEventListener('blur', () => validateField(name));
    el.addEventListener(eventName, () => {
      if (el.classList.contains('is-invalid') || el.classList.contains('is-valid')) {
        validateField(name);
      }
    });
  });

  if (resetBtn) {
    resetBtn.addEventListener('click', () => {
      form.reset();
      Object.keys(fields).forEach((name) => {
        const input = fields[name];
        const errorEl = document.getElementById(`error_${name}`);
        if (input) input.classList.remove('is-valid', 'is-invalid');
        if (errorEl) {
          errorEl.textContent = '';
          errorEl.style.display = 'none';
        }
      });
      if (feedbackBanner) feedbackBanner.classList.add('d-none');
    });
  }

  form.addEventListener('submit', async (event) => {
    event.preventDefault();

    let allValid = true;
    const errorList = [];

    Object.keys(fields).forEach((name) => {
      const ok = validateField(name);
      if (!ok) {
        allValid = false;
        const msg = document.getElementById(`error_${name}`)?.textContent;
        if (msg) errorList.push(msg);
      }
    });

    if (!allValid) {
      showBanner(
        'danger',
        `<strong><i class="bi bi-exclamation-triangle-fill me-2"></i>Validation Failed:</strong> Please fix ${errorList.length} field(s) highlighted in red below.`
      );
      const firstInvalid = form.querySelector('.is-invalid');
      if (firstInvalid) firstInvalid.focus();
      return;
    }

    const csrfToken = form.querySelector('[name="csrfmiddlewaretoken"]')?.value || '';
    const apiUrl = form.dataset.apiUrl;
    const payload = {
      farmer_name: fields.farmer_name.value.trim(),
      email: fields.email.value.trim(),
      phone: fields.phone.value.trim(),
      location: fields.location.value.trim(),
      crop_type: fields.crop_type.value.trim(),
      land_area: fields.land_area.value.trim(),
    };

    try {
      const response = await fetch(apiUrl, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'X-CSRFToken': csrfToken,
        },
        body: JSON.stringify(payload),
      });
      const data = await response.json();

      if (!response.ok || !data.success) {
        const serverErrors = data.errors || {};
        Object.keys(serverErrors).forEach((k) => {
          if (fields[k]) setFieldState(k, serverErrors[k]);
        });
        showBanner(
          'danger',
          `<strong><i class="bi bi-x-circle-fill me-2"></i>Submission Error:</strong> Please review the highlighted fields.`
        );
        return;
      }

      showBanner(
        'success',
        `<div>
          <strong><i class="bi bi-check-circle-fill me-2"></i>Registration Validated & Saved!</strong>
          <div class="mt-1 small">
            Registered <strong>${escapeHtml(data.record.farmer_name)}</strong> (${escapeHtml(data.record.crop_type)}, ${escapeHtml(data.record.land_area)} acres) in ${escapeHtml(data.record.location)}.
          </div>
        </div>`
      );

      if (tableBody) {
        const emptyRow = document.getElementById('noFarmersRow');
        if (emptyRow) emptyRow.remove();

        const tr = document.createElement('tr');
        tr.className = 'table-success';
        tr.innerHTML = `
          <td class="fw-semibold">${escapeHtml(data.record.farmer_name)}</td>
          <td><span class="ag-tag-pill">${escapeHtml(data.record.crop_type)}</span></td>
          <td>${escapeHtml(data.record.land_area)} ac</td>
          <td>${escapeHtml(data.record.location)}</td>
          <td class="small text-muted">${escapeHtml(data.record.phone)}</td>
        `;
        tableBody.prepend(tr);
        setTimeout(() => tr.classList.remove('table-success'), 2200);
      }

      if (totalCountBadge && typeof data.total_registered !== 'undefined') {
        totalCountBadge.textContent = data.total_registered;
      }

      form.reset();
      Object.keys(fields).forEach((name) => {
        if (fields[name]) fields[name].classList.remove('is-valid', 'is-invalid');
      });
    } catch (err) {
      showBanner(
        'danger',
        `<strong><i class="bi bi-wifi-off me-2"></i>Network Error:</strong> Could not reach the Django backend endpoint.`
      );
    }
  });

  function escapeHtml(str) {
    return String(str)
      .replace(/&/g, '&amp;')
      .replace(/</g, '&lt;')
      .replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;')
      .replace(/'/g, '&#39;');
  }
});

