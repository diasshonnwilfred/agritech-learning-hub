/* ==========================================================================
   LAB 7: Client-Side Profile Image Preview & File Validation
   ========================================================================== */

document.addEventListener('DOMContentLoaded', () => {
  const fileInput = document.getElementById('id_avatar');
  const previewImg = document.getElementById('profileAvatarPreview');
  const clientAlert = document.getElementById('avatarClientFeedback');
  const saveBtn = document.getElementById('saveProfileBtn');

  if (!fileInput || !previewImg) return;

  const originalSrc = previewImg.src;
  const ALLOWED_EXT = ['.jpg', '.jpeg', '.png'];
  const MAX_BYTES = 2 * 1024 * 1024; // 2 MB

  function setFeedback(type, text) {
    if (!clientAlert) return;
    if (!text) {
      clientAlert.className = 'd-none';
      clientAlert.textContent = '';
      return;
    }
    clientAlert.className = `alert alert-${type} rounded-4 small mt-3 mb-0`;
    clientAlert.textContent = text;
  }

  fileInput.addEventListener('change', () => {
    const file = fileInput.files && fileInput.files[0];
    if (!file) {
      previewImg.src = originalSrc;
      setFeedback('', '');
      if (saveBtn) saveBtn.disabled = false;
      return;
    }

    const lowerName = file.name.toLowerCase();
    const validExt = ALLOWED_EXT.some((ext) => lowerName.endsWith(ext));
    if (!validExt) {
      previewImg.src = originalSrc;
      setFeedback('danger', 'Invalid file format selected. Please choose a JPG, JPEG, or PNG image.');
      if (saveBtn) saveBtn.disabled = true;
      return;
    }

    if (file.size <= 0) {
      previewImg.src = originalSrc;
      setFeedback('danger', 'The selected file is empty (0 bytes). Please choose a valid image.');
      if (saveBtn) saveBtn.disabled = true;
      return;
    }

    if (file.size > MAX_BYTES) {
      previewImg.src = originalSrc;
      setFeedback('danger', `Selected file (${(file.size / (1024 * 1024)).toFixed(2)} MB) exceeds the 2 MB limit.`);
      if (saveBtn) saveBtn.disabled = true;
      return;
    }

    const reader = new FileReader();
    reader.onload = (e) => {
      previewImg.src = e.target.result;
      setFeedback('success', `Preview ready: ${file.name} (${Math.round(file.size / 1024)} KB). Click "Save Profile" to upload.`);
      if (saveBtn) saveBtn.disabled = false;
    };
    reader.readAsDataURL(file);
  });
});
