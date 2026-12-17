/* An independent coordinate illustration. The benchmark compares validation reports. */
(() => {
  'use strict';
  const section = document.getElementById('coordinate-views');
  if (!section) return;
  const status = document.getElementById('molecule-status');
  const spinButton = document.getElementById('molecule-spin');
  const resetButton = document.getElementById('molecule-reset');
  const prefersReducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)');
  let viewers = [];
  let spinning = !prefersReducedMotion.matches;
  let initialized = false;
  const updateButton = () => {
    spinButton.textContent = spinning ? 'Pause rotation' : 'Play rotation';
    spinButton.setAttribute('aria-pressed', String(spinning));
  };
  const setSpin = () => {
    for (const viewer of viewers) viewer.spin(spinning ? 'y' : false, 0.35, true);
    updateButton();
  };
  updateButton();
  async function init() {
    if (initialized) return;
    initialized = true;
    try {
      if (!window.$3Dmol || !window.PDB_COORDINATES) throw new Error('Viewer assets unavailable');
      const specs = [
        {id:'pdbml-viewer', data:window.PDB_COORDINATES.pdbmlDerived, format:'pdb'},
        {id:'mmcif-viewer', data:window.PDB_COORDINATES.mmcif, format:'cif'}
      ];
      for (const spec of specs) {
        const el = document.getElementById(spec.id);
        const viewer = $3Dmol.createViewer(el, {backgroundColor:'#123942', antialias:true});
        if (!viewer) throw new Error('3D rendering unavailable');
        viewer.addModel(spec.data, spec.format);
        viewer.setStyle({hetflag:false}, {cartoon:{color:'spectrum', thickness:0.45}});
        viewer.zoomTo({hetflag:false});
        viewer.render();
        viewers.push(viewer);
      }
      /* Apply the same initial orientation; users may rotate each view independently. */
      viewers[1].setView(viewers[0].getView());
      viewers[1].render();
      setSpin();
      spinButton.disabled = false;
      resetButton.disabled = false;
      status.textContent = spinning
        ? 'Rotating slowly. Drag a model to explore it.'
        : 'Rotation paused. Drag a model to explore it.';
      const resize = () => viewers.forEach(viewer => { viewer.resize(); viewer.render(); });
      window.addEventListener('resize', resize, {passive:true});
      if ('ResizeObserver' in window) {
        const observer = new ResizeObserver(resize);
        specs.forEach(spec => observer.observe(document.getElementById(spec.id)));
      }
    } catch (error) {
      viewers.forEach(viewer => { try { viewer.spin(false); } catch (_) {} });
      status.textContent = 'The 3D view could not be loaded in this browser. You can still explore the research and source files below.';
      status.classList.add('molecule-error');
      console.warn('Coordinate visualization unavailable:', error);
    }
  }
  spinButton.addEventListener('click', () => {
    spinning = !spinning;
    setSpin();
    status.textContent = spinning ? 'Rotating slowly. Drag a model to explore it.' : 'Rotation paused. Drag a model to explore it.';
  });
  resetButton.addEventListener('click', () => {
    viewers.forEach(viewer => { viewer.zoomTo({hetflag:false}); viewer.render(); });
    viewers[1].setView(viewers[0].getView());
    viewers[1].render();
  });
  if ('IntersectionObserver' in window) {
    const observer = new IntersectionObserver(entries => {
      if (entries.some(entry => entry.isIntersecting)) { observer.disconnect(); init(); }
    }, {rootMargin:'180px'});
    observer.observe(section);
  } else init();
})();
