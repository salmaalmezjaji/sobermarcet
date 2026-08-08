window.addEventListener('DOMContentLoaded', function () {
  const inputs = document.querySelectorAll('input, select');
  inputs.forEach((field) => {
    field.addEventListener('focus', () => field.classList.add('shadow-sm'));
    field.addEventListener('blur', () => field.classList.remove('shadow-sm'));
  });
});
