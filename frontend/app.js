const API = 'http://127.0.0.1:8000/api';

// Дата в шапке
document.getElementById('current-date').textContent = new Date().toLocaleDateString('ru-RU', {
  weekday: 'long', day: 'numeric', month: 'long', year: 'numeric'
});

// Цитаты
const QUOTES = [
  { text: 'Маленькие шаги каждый день — единственный способ добраться куда угодно.', author: 'Дейл Карнеги' },
  { text: 'Дисциплина — это мост между целью и достижением.', author: 'Джим Рон' },
  { text: 'Не важно, насколько медленно ты идёшь — главное не останавливаться.', author: 'Конфуций' },
  { text: 'Каждый эксперт когда-то был новичком.', author: 'Хелен Хейс' },
];

const q = QUOTES[Math.floor(Math.random() * QUOTES.length)];
document.getElementById('quote-text').textContent = q.text;
document.getElementById('quote-author').textContent = `— ${q.author}`;

// Подсказка прогресса
function getHint(pct) {
  if (pct === 0) return 'Начни первую задачу — это самый важный шаг!';
  if (pct < 50)  return 'Хорошее начало! Продолжай двигаться вперёд.';
  if (pct < 80)  return 'Больше половины сделано — отличный прогресс!';
  return 'Почти у цели — не останавливайся!';
}

// Рендер карточки цели
function renderGoal(goal) {
  const deadline = goal.deadline
    ? new Date(goal.deadline).toLocaleDateString('ru-RU', { day: 'numeric', month: 'long' })
    : 'без срока';

  const card = document.createElement('div');
  card.className = 'goal-card';
  card.innerHTML = `
    <div class="goal-icon goal-icon--${goal.category}">${goal.emoji}</div>
    <div class="goal-info">
      <div class="goal-name">${goal.title}</div>
      <div class="goal-meta">${goal.tasks_done} из ${goal.tasks_total} задач · ${deadline}</div>
    </div>
    <div class="goal-right">
      <div class="goal-pct">${goal.progress}%</div>
      <div class="mini-bar">
        <div class="mini-fill mini-fill--${goal.category}" data-w="${goal.progress}"></div>
      </div>
    </div>
  `;
  return card;
}

// Рендер серии дней
function renderStreak(week, count) {
  document.getElementById('streak-label').textContent = `${count} дней подряд!`;
  const container = document.getElementById('streak-days');
  container.innerHTML = '';
  week.forEach((done, i) => {
    const dot = document.createElement('div');
    const isToday = i === week.length - 1;
    dot.className = 'day-dot' + (isToday ? ' day-dot--today' : done ? ' day-dot--done' : '');
    container.appendChild(dot);
  });
}

// Основной рендер
function render(data) {
  document.getElementById('stat-goals').textContent = data.goals.length;
  document.getElementById('stat-tasks').textContent = data.total_tasks_done;
  document.getElementById('stat-streak').textContent = data.streak_days;
  document.getElementById('overall-pct').textContent = data.overall_progress;
  document.getElementById('progress-hint').textContent = getHint(data.overall_progress);

  const list = document.getElementById('goals-list');
  list.innerHTML = '';

  if (data.goals.length === 0) {
    list.innerHTML = `
      <div class="empty-state">
        <div class="empty-state__icon">🎯</div>
        <p>Целей пока нет. Нажми «+ Добавить»!</p>
      </div>`;
  } else {
    data.goals.forEach(g => list.appendChild(renderGoal(g)));
  }

  renderStreak(data.streak_week, data.streak_days);

  setTimeout(() => {
    document.getElementById('progress-fill').style.width = data.overall_progress + '%';
    document.querySelectorAll('.mini-fill[data-w]').forEach(el => {
      el.style.width = el.dataset.w + '%';
    });
  }, 200);
}

// Загрузка данных с API
async function load() {
  try {
    const res = await fetch(`${API}/dashboard/`);
    const data = await res.json();
    render(data);
  } catch (err) {
    console.error(err);
    document.getElementById('goals-list').innerHTML = `
      <div class="empty-state">
        <div class="empty-state__icon">⚠️</div>
        <p>Не удалось подключиться к серверу</p>
      </div>`;
  }
}

document.getElementById('btn-add-goal').addEventListener('click', () => {
  alert('Форма добавления — следующий шаг!');
});

load();