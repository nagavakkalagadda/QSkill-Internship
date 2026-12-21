const form = document.querySelector('#goForm');
const searchInput = document.querySelector('#search');
const submitBtn = document.querySelector('button');

const toggleBtn = () => {
  if (searchInput.value.trim()) submitBtn.classList.remove('disabled');
  else submitBtn.classList.add('disabled');
};

form.addEventListener('submit', (e) => {
  e.preventDefault();
  if (submitBtn.classList.contains('disabled')) {
    searchInput.focus();
    return;
  }
  window.location.href = '/pad/' + encodeURIComponent(searchInput.value.trim());
});

document.getElementById('year').textContent = new Date().getFullYear();
toggleBtn();
searchInput.focus();