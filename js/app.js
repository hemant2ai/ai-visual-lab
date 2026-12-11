import { exportProgressJSON, loadState, resetState, saveState } from "./state.js?v=20261211a";
import { initVisuals } from "./visuals.js?v=20261211a";

let appState = loadState();
let data = {};

async function loadAllData() {
  const v = Date.now();
  const [curriculum, assessments, careers, projects, resources, updates] = await Promise.all([
    fetch(`./data/curriculum.json?v=${v}`, { cache: "no-store" }).then(r => r.json()),
    fetch(`./data/assessments.json?v=${v}`, { cache: "no-store" }).then(r => r.json()),
    fetch(`./data/careers.json?v=${v}`, { cache: "no-store" }).then(r => r.json()),
    fetch(`./data/projects.json?v=${v}`, { cache: "no-store" }).then(r => r.json()),
    fetch(`./data/resources.json?v=${v}`, { cache: "no-store" }).then(r => r.json()),
    fetch(`./data/updates.json?v=${v}`, { cache: "no-store" }).then(r => r.json()),
  ]);
  data = { curriculum, assessments, careers, projects, resources, updates };
}

function applyTheme() {
  document.documentElement.setAttribute("data-theme", appState.theme || "dark");
  const btn = document.getElementById("themeBtn");
  if (btn) btn.textContent = appState.theme === "light" ? "🌙 Dark" : "☀️ Light";
}

function switchView(viewId) {
  document.querySelectorAll(".nav-btn[data-view]").forEach(b => b.classList.toggle("active", b.dataset.view === viewId));
  document.querySelectorAll(".view").forEach(v => v.classList.toggle("active", v.id === `view-${viewId}`));
  window.scrollTo({ top: 0, behavior: "smooth" });
}

function renderCurriculum() {
  const mode = appState.explainMode || "simple";
  const btn = document.getElementById("modeToggleBtn");
  if (btn) btn.textContent = mode === "simple" ? "Mode: Simple (Switch to Technical)" : "Mode: Technical (Switch to Simple)";

  const host = document.getElementById("curriculumHost");
  host.innerHTML = data.curriculum.stages.map(st => `
    <div class="card" style="margin-bottom:16px;">
      <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:8px;">
        <h2 style="margin:0;">Stage ${st.number}: ${st.title}</h2>
        <span class="tag">${st.level}</span>
      </div>
      <p style="color:var(--muted); margin:6px 0 12px;">${st.goal}</p>
      <div class="grid-2">
        ${st.modules.map(m => {
          const stMod = appState.modules[m.id] || "not_started";
          const bookmarked = appState.bookmarks.includes(m.id);
          return `
            <div class="box">
              <div style="display:flex; justify-content:space-between; gap:8px; align-items:start;">
                <strong>${m.title}</strong>
                <span class="tag ${stMod === "mastered" ? "tag-green" : stMod === "completed" ? "tag-amber" : ""}">${stMod.replace("_", " ")}</span>
              </div>
              <p style="margin:8px 0;">${mode === "simple" ? m.simple : m.technical}</p>
              <div style="font-size:0.82rem; color:var(--muted); margin-bottom:8px;">
                <strong>Real-world:</strong> ${m.real_world}<br />
                <strong>Common mistake:</strong> ${m.mistake}
              </div>
              <div style="display:flex; gap:6px; flex-wrap:wrap;">
                <select class="mod-status" data-mid="${m.id}" style="width:auto; padding:4px 8px; font-size:0.8rem;">
                  <option value="not_started" ${stMod === "not_started" ? "selected" : ""}>Not Started</option>
                  <option value="attempted" ${stMod === "attempted" ? "selected" : ""}>Attempted</option>
                  <option value="completed" ${stMod === "completed" ? "selected" : ""}>Completed</option>
                  <option value="mastered" ${stMod === "mastered" ? "selected" : ""}>Mastered</option>
                </select>
                <button class="btn btn-ghost btn-sm toggle-bm" data-mid="${m.id}">${bookmarked ? "★ Saved" : "☆ Bookmark"}</button>
                <button class="btn btn-ghost btn-sm jump-visual" type="button">Visual Lab →</button>
                <a class="btn btn-ghost btn-sm" href="https://github.com/hemant2ai/ai-visual-lab/blob/main/${m.notebook}" target="_blank" rel="noopener">Notebook ↗</a>
              </div>
            </div>
          `;
        }).join("")}
      </div>
    </div>
  `).join("");

  host.querySelectorAll(".mod-status").forEach(sel => {
    sel.addEventListener("change", e => {
      appState.modules[e.target.dataset.mid] = e.target.value;
      saveState(appState);
      const openSearch = () => {
    document.getElementById("searchModal").style.display = "block";
    const inp = document.getElementById("globalSearchInput");
    inp.value = "";
    inp.focus();
    renderGlobalSearch("");
  };
  const closeSearch = () => {
    document.getElementById("searchModal").style.display = "none";
  };
  const renderGlobalSearch = (qRaw) => {
    const q = qRaw.trim().toLowerCase();
    const hits = [];
    data.curriculum.stages.forEach(st => st.modules.forEach(m => {
      if (!q || `${m.title} ${m.simple} ${m.technical}`.toLowerCase().includes(q)) {
        hits.push({ kind: `Stage ${st.number}`, title: m.title, view: "paths" });
      }
    }));
    data.projects.projects.forEach(p => {
      if (!q || `${p.title} ${p.problem}`.toLowerCase().includes(q)) {
        hits.push({ kind: `Project (${p.level})`, title: p.title, view: "projects" });
      }
    }));
    data.careers.pathways.forEach(c => {
      if (!q || `${c.title} ${c.tools.join(" ")}`.toLowerCase().includes(q)) {
        hits.push({ kind: "Career", title: c.title, view: "careers" });
      }
    });
    data.resources.resources.forEach(r => {
      if (!q || `${r.title} ${r.publisher} ${r.topic}`.toLowerCase().includes(q)) {
        hits.push({ kind: r.type, title: r.title, view: "resources" });
      }
    });
    document.getElementById("globalSearchResults").innerHTML = hits.slice(0, 10).map(h => `
      <button class="box" style="text-align:left; cursor:pointer; display:flex; justify-content:space-between; align-items:center;" data-jump="${h.view}">
        <span><strong>${h.title}</strong></span>
        <span class="tag">${h.kind}</span>
      </button>
    `).join("") || `<div style="color:var(--muted);">No matches found.</div>`;
    document.querySelectorAll("[data-jump]").forEach(el => el.addEventListener("click", () => {
      switchView(el.dataset.jump);
      closeSearch();
    }));
  };
  document.getElementById("openSearchBtn").addEventListener("click", openSearch);
  document.getElementById("closeSearchBtn").addEventListener("click", closeSearch);
  document.getElementById("globalSearchInput").addEventListener("input", e => renderGlobalSearch(e.target.value));
  document.addEventListener("keydown", e => {
    if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "k") { e.preventDefault(); openSearch(); }
    if (e.key === "Escape") closeSearch();
  });

  renderCurriculum();
      renderProgressView();
    });
  });
  host.querySelectorAll(".jump-visual").forEach(btnEl => {
    btnEl.addEventListener("click", () => switchView("visuals"));
  });
  host.querySelectorAll(".toggle-bm").forEach(btnEl => {
    btnEl.addEventListener("click", e => {
      const id = e.target.dataset.mid;
      const idx = appState.bookmarks.indexOf(id);
      if (idx >= 0) appState.bookmarks.splice(idx, 1);
      else appState.bookmarks.push(id);
      saveState(appState);
      const openSearch = () => {
    document.getElementById("searchModal").style.display = "block";
    const inp = document.getElementById("globalSearchInput");
    inp.value = "";
    inp.focus();
    renderGlobalSearch("");
  };
  const closeSearch = () => {
    document.getElementById("searchModal").style.display = "none";
  };
  const renderGlobalSearch = (qRaw) => {
    const q = qRaw.trim().toLowerCase();
    const hits = [];
    data.curriculum.stages.forEach(st => st.modules.forEach(m => {
      if (!q || `${m.title} ${m.simple} ${m.technical}`.toLowerCase().includes(q)) {
        hits.push({ kind: `Stage ${st.number}`, title: m.title, view: "paths" });
      }
    }));
    data.projects.projects.forEach(p => {
      if (!q || `${p.title} ${p.problem}`.toLowerCase().includes(q)) {
        hits.push({ kind: `Project (${p.level})`, title: p.title, view: "projects" });
      }
    }));
    data.careers.pathways.forEach(c => {
      if (!q || `${c.title} ${c.tools.join(" ")}`.toLowerCase().includes(q)) {
        hits.push({ kind: "Career", title: c.title, view: "careers" });
      }
    });
    data.resources.resources.forEach(r => {
      if (!q || `${r.title} ${r.publisher} ${r.topic}`.toLowerCase().includes(q)) {
        hits.push({ kind: r.type, title: r.title, view: "resources" });
      }
    });
    document.getElementById("globalSearchResults").innerHTML = hits.slice(0, 10).map(h => `
      <button class="box" style="text-align:left; cursor:pointer; display:flex; justify-content:space-between; align-items:center;" data-jump="${h.view}">
        <span><strong>${h.title}</strong></span>
        <span class="tag">${h.kind}</span>
      </button>
    `).join("") || `<div style="color:var(--muted);">No matches found.</div>`;
    document.querySelectorAll("[data-jump]").forEach(el => el.addEventListener("click", () => {
      switchView(el.dataset.jump);
      closeSearch();
    }));
  };
  document.getElementById("openSearchBtn").addEventListener("click", openSearch);
  document.getElementById("closeSearchBtn").addEventListener("click", closeSearch);
  document.getElementById("globalSearchInput").addEventListener("input", e => renderGlobalSearch(e.target.value));
  document.addEventListener("keydown", e => {
    if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "k") { e.preventDefault(); openSearch(); }
    if (e.key === "Escape") closeSearch();
  });

  renderCurriculum();
      renderProgressView();
    });
  });
}

function renderProjects() {
  document.getElementById("projectsHost").innerHTML = data.projects.projects.map(p => `
    <div class="card">
      <span class="tag ${p.level === "Beginner" ? "tag-green" : p.level === "Intermediate" ? "tag-amber" : ""}">${p.level}</span>
      <h3 style="margin:8px 0 6px;">${p.title}</h3>
      <p style="font-size:0.88rem; color:var(--muted);">${p.problem}</p>
      <div style="font-size:0.82rem; margin-bottom:8px;"><strong>Stack:</strong> ${p.tools.join(", ")}</div>
      <div class="box" style="font-size:0.82rem;"><strong>Pass Rubric:</strong> ${p.rubric}</div>
    </div>
  `).join("");
}

function renderCareers() {
  document.getElementById("careersDisclaimer").textContent = data.careers.disclaimer;
  document.getElementById("careersHost").innerHTML = data.careers.pathways.map(c => `
    <div class="card">
      <h3 style="margin:0 0 6px;">${c.title}</h3>
      <p style="font-size:0.88rem; color:var(--muted); margin-top:0;">${c.overview}</p>
      <div style="font-size:0.83rem;">
        <strong>Foundations:</strong> ${c.foundations.join(", ")}<br />
        <strong>Tools:</strong> ${c.tools.join(", ")}<br />
        <strong>Portfolio Projects:</strong> ${c.projects.join(" · ")}<br />
        <strong>Interview Focus:</strong> ${c.interview_focus}
      </div>
    </div>
  `).join("");
}

function renderAssessments() {
  const qs = data.assessments.questions;
  const correctCount = qs.filter(q => appState.quizzes[q.id] === true).length;
  document.getElementById("quizScoreText").textContent = `${correctCount} / ${qs.length} Passed`;
  document.getElementById("quizHost").innerHTML = qs.map(q => {
    const status = appState.quizzes[q.id];
    return `
      <div class="card" style="margin-bottom:12px;">
        <div style="display:flex; justify-content:space-between; gap:8px;">
          <strong>${q.concept} (Stage ${q.stage} · ${q.difficulty})</strong>
          <span class="tag ${status === true ? "tag-green" : status === false ? "tag-amber" : ""}">
            ${status === true ? "Passed ✓" : status === false ? "Needs Revision" : "Unattempted"}
          </span>
        </div>
        <p>${q.prompt}</p>
        <div style="display:flex; flex-wrap:wrap; gap:8px;">
          ${q.options.map((opt, idx) => `<button class="btn btn-ghost btn-sm ans-btn" data-qid="${q.id}" data-idx="${idx}">${opt}</button>`).join("")}
        </div>
        ${status !== undefined ? `<div class="quiz"><strong>Explanation:</strong> ${q.explanation}</div>` : ""}
      </div>
    `;
  }).join("");

  document.querySelectorAll(".ans-btn").forEach(btn => {
    btn.addEventListener("click", e => {
      const qid = e.target.dataset.qid;
      const idx = Number(e.target.dataset.idx);
      const q = qs.find(x => x.id === qid);
      appState.quizzes[qid] = (idx === q.answer);
      if (!appState.quizzes[qid] && !appState.revision.includes(q.concept)) {
        appState.revision.push(q.concept);
      } else if (appState.quizzes[qid]) {
        appState.revision = appState.revision.filter(c => c !== q.concept);
      }
      saveState(appState);
      renderAssessments();
      renderProgressView();
    });
  });
}

function renderUpdates() {
  document.getElementById("updatesHost").innerHTML = data.updates.updates.map(u => `
    <div class="card">
      <div style="display:flex; justify-content:space-between; gap:8px;">
        <span class="tag">${u.category}</span>
        <span class="tag tag-amber">${u.priority}</span>
      </div>
      <h3 style="margin:8px 0 6px;">${u.title}</h3>
      <p style="font-size:0.88rem; color:var(--muted);">${u.what_changed}</p>
      <div style="font-size:0.83rem;"><strong>Study First:</strong> ${u.study_first}<br /><strong>Who:</strong> ${u.who}</div>
    </div>
  `).join("");
}

function renderResources() {
  const q = (document.getElementById("resSearch")?.value || "").trim().toLowerCase();
  const topic = document.getElementById("resTopic")?.value || "";
  const list = data.resources.resources.filter(r => {
    if (topic && r.topic !== topic) return false;
    if (!q) return true;
    return [r.title, r.publisher, r.topic, r.type, r.why].join(" ").toLowerCase().includes(q);
  });
  document.getElementById("resourcesHost").innerHTML = list.map(r => `
    <div class="card">
      <div style="display:flex; justify-content:space-between; gap:6px; margin-bottom:6px;">
        <span class="tag">${r.topic}</span>
        <span class="tag tag-green">${r.difficulty} · ${r.type}</span>
      </div>
      <a href="${r.url}" target="_blank" rel="noopener" style="color:var(--accent); font-weight:700; text-decoration:none;">${r.title} ↗</a>
      <div style="font-size:0.8rem; color:var(--muted); margin:4px 0;">${r.publisher}</div>
      <div style="font-size:0.85rem;">${r.why}</div>
    </div>
  `).join("");
}

function renderPersonalPlan() {
  const { level, role, hours } = appState.profile;
  const startMsg = {
    zero: "Start at Stage 1 (AI Foundations) → Stage 2 (Python & Classical ML) before touching Deep Learning.",
    python: "Skim Stage 1 → Build Stage 2 (scikit-learn & evals) → Stage 3 (PyTorch).",
    ml: "Focus on Stage 4 (Transformers, LoRA, VRAM) → Stage 5 (RAG, Agents & Evals)."
  }[level];
  const roleObj = data.careers.pathways.find(p => p.id === role) || data.careers.pathways[0];
  document.getElementById("personalPlanOut").innerHTML = `
    <strong>Recommended Start (${hours} hrs/week):</strong> ${startMsg}<br />
    <strong>Target Role:</strong> ${roleObj.title} — focus on <em>${roleObj.tools.join(", ")}</em>.<br />
    <strong>First Capstone:</strong> ${roleObj.projects[0]}
  `;
}

function renderProgressView() {
  const mods = Object.values(appState.modules);
  const completed = mods.filter(v => v === "completed" || v === "mastered").length;
  const mastered = mods.filter(v => v === "mastered").length;
  const quizPassed = Object.values(appState.quizzes).filter(Boolean).length;

  document.getElementById("progSummary").innerHTML = `
    <div class="card"><div class="stat" style="font-size:1.5rem;">${completed}</div><div>Modules Completed</div></div>
    <div class="card"><div class="stat" style="font-size:1.5rem;">${mastered}</div><div>Modules Mastered</div></div>
    <div class="card"><div class="stat" style="font-size:1.5rem;">${quizPassed} / ${data.assessments.questions.length}</div><div>Assessments Passed</div></div>
    <div class="card"><div class="stat" style="font-size:1.5rem;">${appState.bookmarks.length}</div><div>Bookmarks Saved</div></div>
  `;
  document.getElementById("revisionListHost").innerHTML = appState.revision.length
    ? appState.revision.map(c => `<span class="tag tag-amber" style="margin:3px;">${c}</span>`).join("")
    : `<span style="color:var(--muted);">No revision items flagged yet.</span>`;

  const homeProg = document.getElementById("homeProgressSummary");
  if (homeProg) homeProg.textContent = `${completed} modules completed · ${quizPassed}/${data.assessments.questions.length} assessments passed`;
}

async function boot() {
  applyTheme();
  await loadAllData();

  // Populate resource topics
  const topics = [...new Set(data.resources.resources.map(r => r.topic))].sort();
  const sel = document.getElementById("resTopic");
  topics.forEach(t => { const o = document.createElement("option"); o.value = t; o.textContent = t; sel.appendChild(o); });

  // Wire nav
  document.querySelectorAll("[data-view]").forEach(btn => {
    btn.addEventListener("click", () => switchView(btn.dataset.view));
  });
  document.getElementById("themeBtn").addEventListener("click", () => {
    appState.theme = appState.theme === "light" ? "dark" : "light";
    saveState(appState);
    applyTheme();
  });
  document.getElementById("modeToggleBtn").addEventListener("click", () => {
    appState.explainMode = appState.explainMode === "simple" ? "technical" : "simple";
    saveState(appState);
    const openSearch = () => {
    document.getElementById("searchModal").style.display = "block";
    const inp = document.getElementById("globalSearchInput");
    inp.value = "";
    inp.focus();
    renderGlobalSearch("");
  };
  const closeSearch = () => {
    document.getElementById("searchModal").style.display = "none";
  };
  const renderGlobalSearch = (qRaw) => {
    const q = qRaw.trim().toLowerCase();
    const hits = [];
    data.curriculum.stages.forEach(st => st.modules.forEach(m => {
      if (!q || `${m.title} ${m.simple} ${m.technical}`.toLowerCase().includes(q)) {
        hits.push({ kind: `Stage ${st.number}`, title: m.title, view: "paths" });
      }
    }));
    data.projects.projects.forEach(p => {
      if (!q || `${p.title} ${p.problem}`.toLowerCase().includes(q)) {
        hits.push({ kind: `Project (${p.level})`, title: p.title, view: "projects" });
      }
    }));
    data.careers.pathways.forEach(c => {
      if (!q || `${c.title} ${c.tools.join(" ")}`.toLowerCase().includes(q)) {
        hits.push({ kind: "Career", title: c.title, view: "careers" });
      }
    });
    data.resources.resources.forEach(r => {
      if (!q || `${r.title} ${r.publisher} ${r.topic}`.toLowerCase().includes(q)) {
        hits.push({ kind: r.type, title: r.title, view: "resources" });
      }
    });
    document.getElementById("globalSearchResults").innerHTML = hits.slice(0, 10).map(h => `
      <button class="box" style="text-align:left; cursor:pointer; display:flex; justify-content:space-between; align-items:center;" data-jump="${h.view}">
        <span><strong>${h.title}</strong></span>
        <span class="tag">${h.kind}</span>
      </button>
    `).join("") || `<div style="color:var(--muted);">No matches found.</div>`;
    document.querySelectorAll("[data-jump]").forEach(el => el.addEventListener("click", () => {
      switchView(el.dataset.jump);
      closeSearch();
    }));
  };
  document.getElementById("openSearchBtn").addEventListener("click", openSearch);
  document.getElementById("closeSearchBtn").addEventListener("click", closeSearch);
  document.getElementById("globalSearchInput").addEventListener("input", e => renderGlobalSearch(e.target.value));
  document.addEventListener("keydown", e => {
    if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "k") { e.preventDefault(); openSearch(); }
    if (e.key === "Escape") closeSearch();
  });

  renderCurriculum();
  });

  // Profile selectors
  ["profLevel", "profRole", "profHours"].forEach(id => {
    const el = document.getElementById(id);
    if (!el) return;
    el.value = id === "profLevel" ? appState.profile.level : id === "profRole" ? appState.profile.role : appState.profile.hours;
    el.addEventListener("change", () => {
      appState.profile = {
        level: document.getElementById("profLevel").value,
        role: document.getElementById("profRole").value,
        hours: Number(document.getElementById("profHours").value) || 5,
      };
      saveState(appState);
      renderPersonalPlan();
    });
  });

  document.getElementById("resSearch").addEventListener("input", renderResources);
  document.getElementById("resTopic").addEventListener("change", renderResources);

  document.getElementById("exportProgBtn").addEventListener("click", () => exportProgressJSON(appState));
  document.getElementById("importProgInput").addEventListener("change", e => {
    const file = e.target.files?.[0];
    if (!file) return;
    const reader = new FileReader();
    reader.onload = () => {
      try {
        const parsed = JSON.parse(String(reader.result));
        appState = { ...loadState(), ...parsed };
        saveState(appState);
        const openSearch = () => {
    document.getElementById("searchModal").style.display = "block";
    const inp = document.getElementById("globalSearchInput");
    inp.value = "";
    inp.focus();
    renderGlobalSearch("");
  };
  const closeSearch = () => {
    document.getElementById("searchModal").style.display = "none";
  };
  const renderGlobalSearch = (qRaw) => {
    const q = qRaw.trim().toLowerCase();
    const hits = [];
    data.curriculum.stages.forEach(st => st.modules.forEach(m => {
      if (!q || `${m.title} ${m.simple} ${m.technical}`.toLowerCase().includes(q)) {
        hits.push({ kind: `Stage ${st.number}`, title: m.title, view: "paths" });
      }
    }));
    data.projects.projects.forEach(p => {
      if (!q || `${p.title} ${p.problem}`.toLowerCase().includes(q)) {
        hits.push({ kind: `Project (${p.level})`, title: p.title, view: "projects" });
      }
    }));
    data.careers.pathways.forEach(c => {
      if (!q || `${c.title} ${c.tools.join(" ")}`.toLowerCase().includes(q)) {
        hits.push({ kind: "Career", title: c.title, view: "careers" });
      }
    });
    data.resources.resources.forEach(r => {
      if (!q || `${r.title} ${r.publisher} ${r.topic}`.toLowerCase().includes(q)) {
        hits.push({ kind: r.type, title: r.title, view: "resources" });
      }
    });
    document.getElementById("globalSearchResults").innerHTML = hits.slice(0, 10).map(h => `
      <button class="box" style="text-align:left; cursor:pointer; display:flex; justify-content:space-between; align-items:center;" data-jump="${h.view}">
        <span><strong>${h.title}</strong></span>
        <span class="tag">${h.kind}</span>
      </button>
    `).join("") || `<div style="color:var(--muted);">No matches found.</div>`;
    document.querySelectorAll("[data-jump]").forEach(el => el.addEventListener("click", () => {
      switchView(el.dataset.jump);
      closeSearch();
    }));
  };
  document.getElementById("openSearchBtn").addEventListener("click", openSearch);
  document.getElementById("closeSearchBtn").addEventListener("click", closeSearch);
  document.getElementById("globalSearchInput").addEventListener("input", e => renderGlobalSearch(e.target.value));
  document.addEventListener("keydown", e => {
    if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "k") { e.preventDefault(); openSearch(); }
    if (e.key === "Escape") closeSearch();
  });

  renderCurriculum(); renderAssessments(); renderProgressView(); renderPersonalPlan();
      } catch { alert("Invalid progress JSON file."); }
    };
    reader.readAsText(file);
  });
  document.getElementById("resetProgBtn").addEventListener("click", () => {
    if (confirm("Reset all local learning progress, bookmarks, and quiz scores?")) {
      appState = resetState();
      applyTheme(); renderCurriculum(); renderAssessments(); renderProgressView(); renderPersonalPlan();
    }
  });

  const openSearch = () => {
    document.getElementById("searchModal").style.display = "block";
    const inp = document.getElementById("globalSearchInput");
    inp.value = "";
    inp.focus();
    renderGlobalSearch("");
  };
  const closeSearch = () => {
    document.getElementById("searchModal").style.display = "none";
  };
  const renderGlobalSearch = (qRaw) => {
    const q = qRaw.trim().toLowerCase();
    const hits = [];
    data.curriculum.stages.forEach(st => st.modules.forEach(m => {
      if (!q || `${m.title} ${m.simple} ${m.technical}`.toLowerCase().includes(q)) {
        hits.push({ kind: `Stage ${st.number}`, title: m.title, view: "paths" });
      }
    }));
    data.projects.projects.forEach(p => {
      if (!q || `${p.title} ${p.problem}`.toLowerCase().includes(q)) {
        hits.push({ kind: `Project (${p.level})`, title: p.title, view: "projects" });
      }
    }));
    data.careers.pathways.forEach(c => {
      if (!q || `${c.title} ${c.tools.join(" ")}`.toLowerCase().includes(q)) {
        hits.push({ kind: "Career", title: c.title, view: "careers" });
      }
    });
    data.resources.resources.forEach(r => {
      if (!q || `${r.title} ${r.publisher} ${r.topic}`.toLowerCase().includes(q)) {
        hits.push({ kind: r.type, title: r.title, view: "resources" });
      }
    });
    document.getElementById("globalSearchResults").innerHTML = hits.slice(0, 10).map(h => `
      <button class="box" style="text-align:left; cursor:pointer; display:flex; justify-content:space-between; align-items:center;" data-jump="${h.view}">
        <span><strong>${h.title}</strong></span>
        <span class="tag">${h.kind}</span>
      </button>
    `).join("") || `<div style="color:var(--muted);">No matches found.</div>`;
    document.querySelectorAll("[data-jump]").forEach(el => el.addEventListener("click", () => {
      switchView(el.dataset.jump);
      closeSearch();
    }));
  };
  document.getElementById("openSearchBtn").addEventListener("click", openSearch);
  document.getElementById("closeSearchBtn").addEventListener("click", closeSearch);
  document.getElementById("globalSearchInput").addEventListener("input", e => renderGlobalSearch(e.target.value));
  document.addEventListener("keydown", e => {
    if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "k") { e.preventDefault(); openSearch(); }
    if (e.key === "Escape") closeSearch();
  });

  renderCurriculum();
  renderProjects();
  renderCareers();
  renderAssessments();
  renderUpdates();
  renderResources();
  renderPersonalPlan();
  renderProgressView();
  initVisuals();
}

boot();
