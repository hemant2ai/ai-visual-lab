// Anonymous localStorage state management with JSON export/import and reset.
const STATE_KEY = "ai_visual_lab_platform_v3";

const DEFAULT_STATE = {
  theme: "dark",
  explainMode: "simple", // "simple" | "technical"
  profile: { level: "zero", role: "llm", hours: 5 },
  modules: {}, // moduleId -> "attempted" | "completed" | "mastered"
  quizzes: {}, // questionId -> boolean (true if answered correctly)
  bookmarks: [],
  revision: [],
};

export function loadState() {
  try {
    const raw = JSON.parse(localStorage.getItem(STATE_KEY) || "null");
    if (!raw || typeof raw !== "object") return structuredClone(DEFAULT_STATE);
    return {
      ...structuredClone(DEFAULT_STATE),
      ...raw,
      profile: { ...DEFAULT_STATE.profile, ...(raw.profile || {}) },
    };
  } catch {
    return structuredClone(DEFAULT_STATE);
  }
}

export function saveState(state) {
  localStorage.setItem(STATE_KEY, JSON.stringify(state));
}

export function resetState() {
  const fresh = structuredClone(DEFAULT_STATE);
  saveState(fresh);
  return fresh;
}

export function exportProgressJSON(state) {
  const blob = new Blob([JSON.stringify(state, null, 2)], { type: "application/json" });
  const a = document.createElement("a");
  a.href = URL.createObjectURL(blob);
  a.download = `ai_visual_lab_progress_${new Date().toISOString().slice(0, 10)}.json`;
  a.click();
}
