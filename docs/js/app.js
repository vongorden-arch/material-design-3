/* Aura / 形间 — dependency-free interactions for the Material 3 starter.
 * Every component keeps native semantics first and adds only the behavior
 * that cannot be expressed with HTML/CSS alone.
 */
(() => {
  "use strict";

  const root = document.documentElement;
  const $ = (selector, scope = document) => scope.querySelector(selector);
  const $$ = (selector, scope = document) => Array.from(scope.querySelectorAll(selector));
  const storage = {
    get(key) { try { return localStorage.getItem(key); } catch (_) { return null; } },
    set(key, value) { try { localStorage.setItem(key, value); } catch (_) { /* file:// / privacy mode */ } },
  };

  /* ---------- Theme: light/dark/system with no first-paint dependency ---------- */
  const themeButton = $("#themeToggle");
  const themeMeta = $('meta[name="theme-color"]');
  const darkQuery = window.matchMedia("(prefers-color-scheme: dark)");
  let explicitTheme = storage.get("m3starter-theme");
  if (explicitTheme !== "light" && explicitTheme !== "dark") explicitTheme = null;

  function updateSwatches() {
    const map = {
      primary: "--md-sys-color-primary",
      secondary: "--md-sys-color-secondary",
      tertiary: "--md-sys-color-tertiary",
      surface: "--md-sys-color-surface",
    };
    const computed = getComputedStyle(root);
    Object.entries(map).forEach(([name, property]) => {
      const label = $(`.swatch--${name} b`);
      const value = computed.getPropertyValue(property).trim();
      if (label && value) label.textContent = value.toUpperCase();
    });
  }

  function applyTheme(theme) {
    root.dataset.theme = theme;
    if (themeMeta) themeMeta.content = theme === "dark" ? "#141218" : "#FEF7FF";
    if (themeButton) {
      themeButton.setAttribute("aria-label", theme === "dark" ? "切换到浅色模式" : "切换到深色模式");
      themeButton.dataset.tooltip = theme === "dark" ? "切换到浅色" : "切换到深色";
    }
    updateSwatches();
  }

  applyTheme(explicitTheme || (darkQuery.matches ? "dark" : "light"));
  themeButton?.addEventListener("click", () => {
    explicitTheme = root.dataset.theme === "dark" ? "light" : "dark";
    storage.set("m3starter-theme", explicitTheme);
    applyTheme(explicitTheme);
    showSnackbar(explicitTheme === "dark" ? "已切换到深色主题" : "已切换到浅色主题");
  });
  darkQuery.addEventListener?.("change", (event) => {
    if (!explicitTheme) applyTheme(event.matches ? "dark" : "light");
  });

  /* ---------- Decorative motion opt-out (separate from OS reduced-motion) ---------- */
  const calmToggle = $("#calmMotion");
  if (calmToggle) {
    const saved = storage.get("m3starter-calm") === "1";
    calmToggle.checked = saved;
    root.classList.toggle("calm-motion", saved);
    calmToggle.addEventListener("change", () => {
      root.classList.toggle("calm-motion", calmToggle.checked);
      storage.set("m3starter-calm", calmToggle.checked ? "1" : "0");
    });
  }

  /* ---------- Snackbar ---------- */
  const snackbar = $("#snackbar");
  const snackbarText = $("#snackbarText");
  const snackbarAction = $("#snackbarAction");
  const snackbarClose = $("#snackbarClose");
  let snackbarTimer = 0;
  let snackbarActionCallback = null;

  function hideSnackbar() {
    if (!snackbar) return;
    window.clearTimeout(snackbarTimer);
    snackbar.hidden = true;
    snackbarAction.hidden = true;
    snackbarActionCallback = null;
  }

  function showSnackbar(message, actionLabel = "", onAction = null) {
    if (!snackbar) return;
    window.clearTimeout(snackbarTimer);
    snackbarText.textContent = message;
    if (actionLabel) {
      snackbarAction.hidden = false;
      snackbarAction.textContent = actionLabel;
      snackbarActionCallback = onAction || (() => showSnackbar("已撤销上一步操作"));
    } else {
      snackbarAction.hidden = true;
      snackbarActionCallback = null;
    }
    snackbar.hidden = false;
    snackbar.style.animation = "none";
    void snackbar.offsetWidth;
    snackbar.style.animation = "";
    // Keep action messages up long enough to read and operate.
    snackbarTimer = window.setTimeout(hideSnackbar, actionLabel ? 7000 : 4200);
  }

  snackbarAction?.addEventListener("click", () => {
    const callback = snackbarActionCallback;
    hideSnackbar();
    if (callback) callback();
  });
  snackbarClose?.addEventListener("click", hideSnackbar);

  // Any button with data-toast raises a non-blocking status message.
  document.addEventListener("click", (event) => {
    const trigger = event.target.closest("[data-toast]");
    if (!trigger) return;
    const ownerDialog = trigger.closest("dialog[open]");
    if (ownerDialog) ownerDialog.close();
    showSnackbar(trigger.dataset.toast, trigger.dataset.action || "");
  });

  /* ---------- Native dialogs: create / delete / search / sheet ---------- */
  const createDialog = $("#createDialog");
  const deleteDialog = $("#deleteDialog");
  const searchDialog = $("#searchDialog");
  const sheetDialog = $("#sheetDialog");

  function openCreateDialog() {
    if (!createDialog) return;
    if (sheetDialog?.open) sheetDialog.close();
    if (!createDialog.open) createDialog.showModal();
    requestAnimationFrame(() => $("#newProjectName")?.focus());
  }

  $$("[data-open-create]").forEach((button) => button.addEventListener("click", openCreateDialog));
  $$("[data-close]").forEach((button) => {
    button.addEventListener("click", () => button.closest("dialog")?.close());
  });
  $$("dialog").forEach((dialog) => {
    // Native dialog backdrop is the dialog element itself.
    dialog.addEventListener("click", (event) => {
      if (event.target === dialog) dialog.close();
    });
  });

  $("#createForm")?.addEventListener("submit", (event) => {
    event.preventDefault();
    const form = event.currentTarget;
    if (!form.reportValidity()) return;
    const input = $("#newProjectName");
    const name = input.value.trim();
    createDialog.close();
    form.reset();
    showSnackbar(`已创建「${name}」`, "查看", () => showSnackbar(`已打开「${name}」`));
  });

  $("#confirmDelete")?.addEventListener("click", () => {
    deleteDialog?.close();
    showSnackbar("已把「灵感工坊」移到回收站", "撤销", () => showSnackbar("已恢复「灵感工坊」"));
  });

  // Search dialog
  const searchTrigger = $("#searchTrigger");
  const searchInput = $("#searchInput");
  const searchResults = $$("#searchResults a");
  const searchEmpty = $("#searchEmpty");

  function filterSearch() {
    const query = (searchInput?.value || "").trim().toLowerCase();
    let visible = 0;
    searchResults.forEach((result) => {
      const haystack = `${result.dataset.search || ""} ${result.textContent}`.toLowerCase();
      const match = !query || haystack.includes(query);
      result.hidden = !match;
      if (match) visible += 1;
    });
    if (searchEmpty) searchEmpty.hidden = visible > 0;
  }

  function openSearch() {
    if (!searchDialog) return;
    if (!searchDialog.open) searchDialog.showModal();
    if (searchInput) searchInput.value = "";
    filterSearch();
    requestAnimationFrame(() => searchInput?.focus());
  }

  searchTrigger?.addEventListener("click", openSearch);
  searchInput?.addEventListener("input", filterSearch);
  searchInput?.addEventListener("keydown", (event) => {
    // type="search" otherwise treats Escape as "clear" only; in a modal search
    // palette the familiar expectation is that Escape dismisses the palette.
    if (event.key === "Escape") {
      event.preventDefault();
      searchDialog?.close();
    }
  });
  searchResults.forEach((result) => result.addEventListener("click", () => searchDialog.close()));
  document.addEventListener("keydown", (event) => {
    if ((event.metaKey || event.ctrlKey) && event.key.toLowerCase() === "k") {
      event.preventDefault();
      if (searchDialog?.open) searchDialog.close();
      else openSearch();
    }
  });

  // Bottom / side sheet
  $("[data-open-sheet]")?.addEventListener("click", () => {
    if (sheetDialog && !sheetDialog.open) sheetDialog.showModal();
  });

  /* ---------- Bookmark toggle ---------- */
  const bookmark = $("#bookmarkToggle");
  bookmark?.addEventListener("click", () => {
    const wasPressed = bookmark.getAttribute("aria-pressed") === "true";
    const next = !wasPressed;
    bookmark.setAttribute("aria-pressed", String(next));
    bookmark.dataset.tooltip = next ? "取消收藏" : "收藏";
    const iconUse = bookmark.querySelector("use");
    iconUse?.setAttribute("href", next ? "#i-bookmark-filled" : "#i-bookmark");
    showSnackbar(next ? "已收藏到灵感集" : "已取消收藏");
  });

  /* ---------- Filter / input chips ---------- */
  document.addEventListener("click", (event) => {
    const chip = event.target.closest(".chip[aria-pressed]");
    if (!chip) return;
    chip.setAttribute("aria-pressed", String(chip.getAttribute("aria-pressed") !== "true"));
  });

  /* ---------- Menu button with APG menu keyboard model ---------- */
  const menuButton = $("#menuButton");
  const actionMenu = $("#actionMenu");
  const menuItems = () => (actionMenu ? $$('[role="menuitem"]', actionMenu) : []);
  let suppressMenuPointerClose = false;

  function openMenu(focusFirst = false) {
    if (!actionMenu || !menuButton) return;
    actionMenu.hidden = false;
    menuButton.setAttribute("aria-expanded", "true");
    if (focusFirst) menuItems()[0]?.focus();
  }

  function closeMenu(restoreFocus = false) {
    if (!actionMenu || !menuButton || actionMenu.hidden) return;
    actionMenu.hidden = true;
    menuButton.setAttribute("aria-expanded", "false");
    if (restoreFocus) menuButton.focus();
  }

  menuButton?.addEventListener("click", (event) => {
    event.stopPropagation();
    if (actionMenu.hidden) openMenu(false);
    else closeMenu(false);
  });
  menuButton?.addEventListener("keydown", (event) => {
    if (event.key === "ArrowDown" || event.key === "Enter" || event.key === " ") {
      event.preventDefault();
      openMenu(true);
    }
  });
  actionMenu?.addEventListener("keydown", (event) => {
    const items = menuItems();
    const current = items.indexOf(document.activeElement);
    let next = -1;
    if (event.key === "ArrowDown") next = (current + 1) % items.length;
    else if (event.key === "ArrowUp") next = (current - 1 + items.length) % items.length;
    else if (event.key === "Home") next = 0;
    else if (event.key === "End") next = items.length - 1;
    else if (event.key === "Escape") {
      event.preventDefault();
      closeMenu(true);
      return;
    } else if (event.key === "Tab") {
      closeMenu(false);
      return;
    }
    if (next >= 0) {
      event.preventDefault();
      items[next].focus();
    }
  });
  actionMenu?.addEventListener("click", (event) => {
    const item = event.target.closest('[role="menuitem"]');
    if (!item) return;
    event.stopPropagation();
    if (item.hasAttribute("data-open-delete")) {
      closeMenu(false);
      deleteDialog?.showModal();
      return;
    }
    closeMenu(true);
    showSnackbar(`${item.textContent.replace(/⌘ D/g, "").trim()} · 已执行`);
  });
  actionMenu?.addEventListener("pointerdown", (event) => {
    // Keep pointerdown inside the popup from being treated as an outside click.
    event.stopPropagation();
  });
  document.addEventListener("pointerdown", (event) => {
    if (!event.target.closest(".menu-anchor")) closeMenu(false);
  });
  document.addEventListener("keydown", (event) => {
    if (event.key === "Escape" && actionMenu && !actionMenu.hidden) closeMenu(true);
  });

  /* ---------- Connected button group (single-select radiogroup) ---------- */
  $$("[data-connected]").forEach((group) => {
    const items = $$('[role="radio"]', group);
    function select(index, moveFocus = true) {
      items.forEach((item, i) => {
        const selected = i === index;
        item.classList.toggle("is-selected", selected);
        item.setAttribute("aria-checked", String(selected));
        item.tabIndex = selected ? 0 : -1;
      });
      if (moveFocus) items[index]?.focus();
    }
    items.forEach((item, index) => {
      item.addEventListener("click", () => select(index, false));
      item.addEventListener("keydown", (event) => {
        let next = null;
        if (event.key === "ArrowRight" || event.key === "ArrowDown") next = (index + 1) % items.length;
        else if (event.key === "ArrowLeft" || event.key === "ArrowUp") next = (index - 1 + items.length) % items.length;
        else if (event.key === "Home") next = 0;
        else if (event.key === "End") next = items.length - 1;
        else if (event.key === " " || event.key === "Enter") {
          event.preventDefault();
          select(index, true);
          return;
        }
        if (next !== null) {
          event.preventDefault();
          select(next, true);
        }
      });
    });
  });

  /* ---------- Tabs with roving tabindex ---------- */
  $$("[data-tabs]").forEach((wrap) => {
    const tabs = $$('[role="tab"]', wrap);
    function activate(tab, moveFocus = true) {
      tabs.forEach((item) => {
        const active = item === tab;
        item.classList.toggle("is-active", active);
        item.setAttribute("aria-selected", String(active));
        item.tabIndex = active ? 0 : -1;
        const panel = document.getElementById(item.getAttribute("aria-controls"));
        if (panel) panel.hidden = !active;
      });
      if (moveFocus) tab.focus();
    }
    tabs.forEach((tab, index) => {
      tab.addEventListener("click", () => activate(tab, false));
      tab.addEventListener("keydown", (event) => {
        let next = null;
        if (event.key === "ArrowRight") next = (index + 1) % tabs.length;
        else if (event.key === "ArrowLeft") next = (index - 1 + tabs.length) % tabs.length;
        else if (event.key === "Home") next = 0;
        else if (event.key === "End") next = tabs.length - 1;
        else if (event.key === " " || event.key === "Enter") {
          event.preventDefault();
          activate(tab, true);
          return;
        }
        if (next !== null) {
          event.preventDefault();
          activate(tabs[next], true);
        }
      });
    });
  });

  /* ---------- Draft form + range output ---------- */
  const hours = $("#hours");
  const hoursOut = $("#hoursOut");
  function syncHours() {
    if (hours && hoursOut) hoursOut.textContent = `${hours.value} 小时`;
  }
  hours?.addEventListener("input", syncHours);
  syncHours();

  $("#draftForm")?.addEventListener("submit", (event) => {
    event.preventDefault();
    const form = event.currentTarget;
    if (!form.reportValidity()) {
      $("#projectName")?.focus();
      return;
    }
    const nameInput = $("#projectName");
    const name = nameInput.value.trim();
    const note = $("#projectNote")?.value.trim();
    showSnackbar(note ? `「${name}」已保存 · ${note}` : `「${name}」已保存为草稿`);
    form.reset();
    if (hours) hours.value = "6";
    syncHours();
  });

  /* ---------- Reset checklist + progressbar ---------- */
  const checklist = $("#resetChecklist");
  const checklistTasks = checklist ? $$('input[type="checkbox"]', checklist) : [];
  const checklistBar = $("#checkProgress > span");
  const checklistCount = $("#checkCount");
  const checklistProgress = $("#checkProgress");
  function updateChecklist() {
    if (!checklistProgress || !checklistTasks.length) return;
    const completed = checklistTasks.filter((input) => input.checked).length;
    if (checklistCount) checklistCount.textContent = String(completed);
    if (checklistBar) checklistBar.style.width = `${(completed / checklistTasks.length) * 100}%`;
    checklistProgress.setAttribute("aria-valuenow", String(completed));
    checklistProgress.setAttribute("aria-valuetext", `${completed} / ${checklistTasks.length} 已完成`);
  }
  checklistTasks.forEach((input) => input.addEventListener("change", updateChecklist));
  updateChecklist();

  /* ---------- Navigation state + current section ---------- */
  const navLinks = $$("[data-nav]");
  function setActiveNav(id) {
    navLinks.forEach((link) => {
      const active = link.dataset.nav === id;
      link.classList.toggle("is-active", active);
      if (active) link.setAttribute("aria-current", "page");
      else link.removeAttribute("aria-current");
    });
  }
  navLinks.forEach((link) => link.addEventListener("click", () => setActiveNav(link.dataset.nav)));

  const observedSections = ["home", "lab", "library", "about"]
    .map((id) => document.getElementById(id))
    .filter(Boolean);
  if ("IntersectionObserver" in window && observedSections.length) {
    const spy = new IntersectionObserver((entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) setActiveNav(entry.target.id);
      });
    }, { rootMargin: "-22% 0px -58% 0px", threshold: [0, 0.05, 0.2, 0.5] });
    observedSections.forEach((section) => spy.observe(section));
  }
})();
