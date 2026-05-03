/* ===== 脚本区块 1:来自 inline-script-1.js ===== */
;(function () {
  try {
    !function(o,c){var n=c.documentElement,t=" w-mod-";n.className+=t+"js",("ontouchstart"in o||o.DocumentTouch&&c instanceof DocumentTouch)&&(n.className+=t+"touch")}(window,document);
  } catch (error) {
    console.error('[scripts.js] 脚本区块 1 执行失败:', error);
  }
})();
/* ===== 脚本区块 14:导航 Logo 滚动切换 ===== */
;(function () {
  try {
    const SCROLL_THRESHOLD = 48;

    const syncWordmarkState = () => {
      const wraps = document.querySelectorAll(".nav_logo_wrap");
      if (!wraps.length) return;

      const isScrolled = window.scrollY > SCROLL_THRESHOLD;
      wraps.forEach((wrap) => {
        wrap.classList.toggle("is-scrolled-wordmark", isScrolled);
      });
    };

    if (document.readyState === "loading") {
      document.addEventListener("DOMContentLoaded", syncWordmarkState);
    } else {
      syncWordmarkState();
    }

    window.addEventListener("scroll", syncWordmarkState, { passive: true });
  } catch (error) {
    console.error("[scripts.js] 脚本区块 14 执行失败:", error);
  }
})();
/* ===== 脚本区块 2:来自 inline-script-2.js ===== */
;(function () {
  try {
    if (localStorage.getItem('intellimize_data_tracking_type') !== 'optOut') { localStorage.removeItem('intellimize_opt_out_117895469'); } if (localStorage.getItem('intellimize_data_tracking_type') !== 'optOut') { localStorage.setItem('intellimize_data_tracking_type', 'optOut'); }
  } catch (error) {
    console.error('[scripts.js] 脚本区块 2 执行失败:', error);
  }
})();
/* ===== 脚本区块 3:来自 inline-script-3.js ===== */
;(function () {
  try {
    (function(e){var s={r:[]};e.wf={r:s.r,ready:t=>{s.r.push(t)}}})(window)
  } catch (error) {
    console.error('[scripts.js] 脚本区块 3 执行失败:', error);
  }
})();
/* ===== 脚本区块 4:来自 inline-script-4.js ===== */
;(function () {
  try {
    (function(e,t,p){var n=document.documentElement,s={p:[],r:[]},u={p:s.p,r:s.r,push:function(e){s.p.push(e)},ready:function(e){s.r.push(e)}};e.intellimize=u,n.className+=" "+p,setTimeout(function(){n.className=n.className.replace(RegExp(" ?"+p),"")},t)})(window, 4000, 'anti-flicker')
  } catch (error) {
    console.error('[scripts.js] 脚本区块 4 执行失败:', error);
  }
})();
/* ===== 脚本区块 5:来自 inline-script-5.js ===== */
;(function () {
  try {
    var wfClientScript=document.createElement("script");wfClientScript.src="https://cdn.intellimize.co/snippet/117895469.js",wfClientScript.async=!0,wfClientScript.onerror=function(){document.documentElement.className=document.documentElement.className.replace(RegExp(" ?anti-flicker"),"")},document.head.appendChild(wfClientScript);
  } catch (error) {
    console.error('[scripts.js] 脚本区块 5 执行失败:', error);
  }
})();
/* ===== 脚本区块 6:来自 inline-script-6.js ===== */
;(function () {
  try {
    (function () {
        window.addEventListener('load', () => {
          const section = document.querySelector('[data-scroll="section"]');
          if (!section) return;

          const prefersReducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
          const bg = section.querySelector('[data-scroll="bg"]');
          const container = section.querySelector('[data-scroll="container"]');
          const title = section.querySelector('.duraldar-cta_title');
          const subtitle = section.querySelector('[data-scroll="subtitle"]');
          const button = section.querySelector('[data-scroll="button"]');
          const asset = section.querySelector('.duraldar-cta-asset-image');
          const revealTargets = [title, asset, subtitle, button].filter(Boolean);

          const setupNativeScrollMotion = () => {
            if (!bg || !container) return;

            const bgStyle = window.getComputedStyle(bg);
            const parsePx = (value, fallback = 0) => {
              const parsed = Number.parseFloat(value || '');
              return Number.isFinite(parsed) ? parsed : fallback;
            };

            const startMaxWidth = parsePx(bgStyle.maxWidth, bg.getBoundingClientRect().width);
            const startMarginTop = parsePx(bgStyle.marginTop, 0);
            const startMarginBottom = parsePx(bgStyle.marginBottom, 0);
            const startBorderRadius = parsePx(bgStyle.borderTopLeftRadius, 0);
            const targetContainerMargin = window.matchMedia('(max-width: 479px)').matches ? 32 : 64;

            const clamp = (v, min, max) => Math.min(max, Math.max(min, v));
            const lerp = (a, b, t) => a + (b - a) * t;

            let ticking = false;
            const update = () => {
              ticking = false;
              const rect = section.getBoundingClientRect();
              const vh = window.innerHeight || 1;
              const start = vh * 0.7;
              const end = vh * 0.4;
              const progress = clamp((start - rect.top) / Math.max(start - end, 1), 0, 1);

              const targetWidth = window.innerWidth;
              bg.style.maxWidth = `${lerp(startMaxWidth, targetWidth, progress)}px`;
              bg.style.marginTop = `${lerp(startMarginTop, 0, progress)}px`;
              bg.style.marginBottom = `${lerp(startMarginBottom, 0, progress)}px`;
              bg.style.borderRadius = `${lerp(startBorderRadius, 0, progress)}px`;
              container.style.marginTop = `${lerp(0, targetContainerMargin, progress)}px`;
              container.style.marginBottom = `${lerp(0, targetContainerMargin, progress)}px`;
            };

            const onScrollOrResize = () => {
              if (ticking) return;
              ticking = true;
              requestAnimationFrame(update);
            };

            update();
            window.addEventListener('scroll', onScrollOrResize, { passive: true });
            window.addEventListener('resize', onScrollOrResize);
          };

          const hasGsap = typeof gsap !== 'undefined' && typeof ScrollTrigger !== 'undefined';

          if (prefersReducedMotion) {
            section.classList.add('is-motion-reduced');
            return;
          }

          if (!hasGsap) {
            section.classList.add('is-motion-fallback');
            setupNativeScrollMotion();
            return;
          }

          gsap.registerPlugin(ScrollTrigger);

          const getStartState = () => {
            const prev = bg.style.cssText;
            bg.style.cssText = '';
            const cs = getComputedStyle(bg);
            const state = {
              maxWidth: cs.maxWidth,
              marginTop: cs.marginTop,
              marginBottom: cs.marginBottom,
              borderRadius: cs.borderRadius,
            };
            bg.style.cssText = prev;
            return state;
          };

          section.classList.add('is-motion-ready');
          if (revealTargets.length) {
            gsap.set(revealTargets, { opacity: 0, y: '10%' });
          }

          const HERO_DELAY_MS = 1400;
          const REVEAL_FAILSAFE_MS = 4200;

          setTimeout(() => {
            let scrubTriggers = [];
            let revealTimeline = null;

            const buildScrubAnimation = () => {
              scrubTriggers.forEach((t) => t.kill());
              scrubTriggers = [];

              if (!bg || !container) return;

              const startState = getStartState();
              const isMobile = window.matchMedia('(max-width: 479px)').matches;
              const containerMargin = isMobile ? '2rem' : '4rem';

              gsap.set(bg, startState);
              gsap.set(container, { marginTop: 0, marginBottom: 0 });

              const tl = gsap
                .timeline({
                  scrollTrigger: {
                    trigger: section,
                    start: 'center 70%',
                    end: 'center 40%',
                    scrub: 0.8,
                    invalidateOnRefresh: true,
                  },
                })
                .fromTo(bg, startState, { maxWidth: '100%', marginTop: 0, marginBottom: 0, borderRadius: '0px', ease: 'power2.out' }, 0)
                .fromTo(container, { marginTop: 0, marginBottom: 0 }, { marginTop: containerMargin, marginBottom: containerMargin, ease: 'power2.out' }, 0.05);

              scrubTriggers.push(tl.scrollTrigger);
            };

            const buildRevealAnimation = () => {
              if (revealTimeline) {
                revealTimeline.scrollTrigger && revealTimeline.scrollTrigger.kill();
                revealTimeline.kill();
                revealTimeline = null;
              }

              if (!revealTargets.length) return;

              revealTimeline = gsap.timeline({
                scrollTrigger: {
                  trigger: title || subtitle || section,
                  start: 'top bottom',
                  once: true,
                },
                defaults: { ease: 'power2.out' },
              });

              if (title) revealTimeline.to(title, { opacity: 1, y: '0%', duration: 0.7 }, 0);
              if (asset) revealTimeline.to(asset, { opacity: 1, y: '0%', duration: 0.7 }, 0);
              if (subtitle) revealTimeline.to(subtitle, { opacity: 1, y: '0%', duration: 0.6 }, '>-0.1');
              if (button) revealTimeline.to(button, { opacity: 1, y: '0%', duration: 0.6 }, '>-0.1');
            };

            buildScrubAnimation();
            buildRevealAnimation();
            ScrollTrigger.refresh();

            let resizeQueued = false;
            let lastWidth = window.innerWidth;

            window.addEventListener('resize', () => {
              if (resizeQueued) return;
              resizeQueued = true;

              requestAnimationFrame(() => {
                resizeQueued = false;
                if (window.innerWidth === lastWidth) return;
                lastWidth = window.innerWidth;

                buildScrubAnimation();

                if (revealTimeline && revealTimeline.scrollTrigger && !revealTimeline.scrollTrigger.progress) {
                  buildRevealAnimation();
                }

                ScrollTrigger.refresh();
              });
            });
          }, HERO_DELAY_MS);

          // file:// 或外链异常时,确保不会长期停留在透明态
          setTimeout(() => {
            revealTargets.forEach((el) => {
              if (!el) return;
              const computed = window.getComputedStyle(el);
              if (Number.parseFloat(computed.opacity || '1') < 0.95) {
                el.style.opacity = '1';
                el.style.transform = 'translateY(0)';
              }
            });
          }, REVEAL_FAILSAFE_MS);
        });
      })();
  } catch (error) {
    console.error('[scripts.js] 脚本区块 6 执行失败:', error);
  }
})();
/* ===== 脚本区块 7:来自 inline-script-7.js ===== */
;(function () {
  try {
    document.addEventListener("DOMContentLoaded", () => {
      const year = new Date().getFullYear();
      document.querySelectorAll('[data-year="true"]').forEach(el => el.textContent = year);
    });
  } catch (error) {
    console.error('[scripts.js] 脚本区块 7 执行失败:', error);
  }
})();
/* ===== 脚本区块 8:来自 inline-script-8.js ===== */
;(function () {
  try {
    (function () {
        function getLottieRuntime() {
          if (window.lottie && typeof window.lottie.loadAnimation === "function") {
            return window.lottie;
          }
          try {
            const wf = window.Webflow;
            if (wf && typeof wf.require === "function") {
              const pkg = wf.require("lottie");
              if (pkg && pkg.lottie && typeof pkg.lottie.loadAnimation === "function") {
                if (!window.lottie) window.lottie = pkg.lottie;
                return pkg.lottie;
              }
            }
          } catch (_) {
            /* Webflow 未就绪或设计器外 require 不可用 */
          }
          return null;
        }

        function loadLottieFromCdn() {
          return new Promise((resolve, reject) => {
            const existing = getLottieRuntime();
            if (existing) {
              resolve(existing);
              return;
            }
            if (document.querySelector('script[data-lottie-fallback="1"]')) {
              reject(new Error("[lottie] CDN fallback already loading"));
              return;
            }
            const s = document.createElement("script");
            s.src = "https://cdnjs.cloudflare.com/ajax/libs/lottie-web/5.12.2/lottie.min.js";
            s.async = true;
            s.crossOrigin = "anonymous";
            s.dataset.lottieFallback = "1";
            s.onload = () => {
              const lt = window.lottie || window.bodymovin;
              if (lt && typeof lt.loadAnimation === "function") {
                if (!window.lottie) window.lottie = lt;
                resolve(window.lottie);
              } else {
                reject(new Error("[lottie] CDN 已加载但未找到 loadAnimation"));
              }
            };
            s.onerror = () => reject(new Error("[lottie] CDN 脚本加载失败"));
            document.head.appendChild(s);
          });
        }

        function waitForLottie(timeoutMs = 12000) {
          return new Promise((resolve, reject) => {
            const start = performance.now();
            let cdnStarted = false;
            let settled = false;

            function settle(fn) {
              if (settled) return;
              settled = true;
              fn();
            }

            function check() {
              const lt = getLottieRuntime();
              if (lt) {
                settle(() => resolve(lt));
                return;
              }
              const elapsed = performance.now() - start;
              if (!cdnStarted && elapsed > 600) {
                cdnStarted = true;
                loadLottieFromCdn()
                  .then((api) => settle(() => resolve(api)))
                  .catch(() => {
                    /* 仍由 RAF 超时兜底 */
                  });
              }
              if (elapsed > timeoutMs) {
                const lt2 = getLottieRuntime();
                if (lt2) {
                  settle(() => resolve(lt2));
                  return;
                }
                settle(() => {
                  console.error("[lottie] 在超时时间内未获得 Lottie 运行时，请检查网络或 Webflow 脚本是否加载成功");
                  reject(new Error("[lottie] not available within timeout"));
                });
                return;
              }
              requestAnimationFrame(check);
            }
            check();
          });
        }

        // ---- controller ----
        // 说明:
        // 该控制器统一管理页面内所有 [data-lottie] 动画节点,职责包括:
        // 0) data-lottie-mode="full" 时按 JSON 全长自动推断帧范围(入场播一遍后整段循环),无需 data-frames-in / data-frames-loop
        // 1) 首次进入视口时按策略播放(入场帧 + 循环帧)
        // 2) 离开视口时暂停,减少 CPU/GPU 占用
        // 3) 响应 prefers-reduced-motion、页面可见性变化、bfcache 恢复等场景
        // 4) 在不同脚本加载顺序下,确保 lottie 库可用后再初始化
        class LottieScrollController {
          constructor() {
            //console.log('[LottieDebug] Initializing LottieScrollController');
            this.animations = new Map();
            this.observer = null;
            this.mq = window.matchMedia("(prefers-reduced-motion: reduce)");
            this.prefersReducedMotion = this.mq.matches;
            //console.log('[LottieDebug] Reduced motion preference:', this.prefersReducedMotion);

            const onMQChange = (e) => {
              this.prefersReducedMotion = e.matches;
              //console.log('[LottieDebug] Motion preference changed:', e.matches);
              this.animations.forEach((_, el) => (e.matches ? this.setStaticMode(el) : this.resetAnimation(el)));
            };
            if (this.mq.addEventListener) this.mq.addEventListener("change", onMQChange);
            else if (this.mq.addListener) this.mq.addListener(onMQChange);

            document.addEventListener("visibilitychange", () => {
              //console.log('[LottieDebug] Visibility changed. Hidden:', document.hidden);
              if (document.hidden) this.pauseAll();
              else if (!this.prefersReducedMotion) this.resumeAll();
            });

            this.injectThemeCSS();
          }

          // ---------- lifecycle ----------
          async mount(root = document) {
            //console.log('[LottieDebug] Mounting controller on:', root === document ? 'document' : 'custom root');
            // ensure lottie is available (handles per-page script order differences)
            try {
              await waitForLottie();
            } catch (e) {
              console.error("[lottie] 控制器未启动:", e);
              return;
            }

            if (this.observer) this.observer.disconnect();
            this.observer = new IntersectionObserver(
              (entries) => {
                entries.forEach((entry) => {
                  //console.log('[LottieDebug] Intersection change:', entry.target.dataset.lottieSrc, 'Visible:', entry.isIntersecting);
                  if (entry.isIntersecting) this.handleIntersection(entry.target);
                  else this.handleExitIntersection(entry.target);
                });
              },
              { root: null, rootMargin: "0px 0px -1px 0px", threshold: 0 },
            );

            const targets = Array.from(root.querySelectorAll("[data-lottie]"));
            //console.log('[LottieDebug] Found', targets.length, 'Lottie elements');
            targets.forEach((el) => this.initEl(el));

            // kick once right after observe to cover "already visible" at first paint
            requestAnimationFrame(() => {
              targets.forEach((el) => {
                if (this.isInViewport(el, 0.1)) {
                  //console.log('[LottieDebug] Element already in viewport:', el.dataset.lottieSrc);
                  this.handleIntersection(el);
                }
              });
            });

            // final kick after fonts/images settle
            window.addEventListener(
              "load",
              () => {
                //console.log('[LottieDebug] Window loaded, checking visibility of all animations');
                this.animations.forEach((_, el) => {
                  if (this.isInViewport(el, 0.1)) this.handleIntersection(el);
                });
              },
              { once: true },
            );
          }

          unmount(root = document) {
            //console.log('[LottieDebug] Unmounting controller');
            const toDestroy = [];
            this.animations.forEach((_, el) => {
              if (root.contains(el)) toDestroy.push(el);
            });
            //console.log('[LottieDebug] Destroying', toDestroy.length, 'animations');
            toDestroy.forEach((el) => this.destroyAnimation(el));
            if (this.observer) this.observer.disconnect();
            this.observer = null;
          }

          // ---------- element init ----------
          initEl(el) {
            // avoid duplicate init within same page
            if (el.dataset.lottieInit === "true") {
              //console.warn('[LottieDebug] Element already initialized:', el.dataset.lottieSrc);
              return;
            }

            const src = el.dataset.lottieSrc;
            const speed = parseFloat(el.dataset.lottieSpeed) || 1;
            const mode = (el.dataset.lottieMode || "").toLowerCase();
            const framesInParsed = this.parseFrames(el.dataset.framesIn);
            const framesLoopParsed = this.parseFrames(el.dataset.framesLoop);
            const fullMode = mode === "full";

            if (!src) {
              //console.error('[LottieDebug] Missing data-lottie-src');
              return;
            }
            if (!fullMode && (!framesInParsed || !framesLoopParsed)) {
              //console.error('[LottieDebug] Invalid configuration for element:', {src, speed, framesIn: framesInParsed, framesLoop: framesLoopParsed});
              return;
            }

            //console.log('[LottieDebug] Initializing element:', el.dataset.lottieSrc);
            el.dataset.lottieInit = "true";

            const framesIn = fullMode ? { start: 0, end: 0 } : framesInParsed;
            const framesLoop = fullMode ? { start: 0, end: 0 } : framesLoopParsed;

            let resolvedSrc = src;
            try {
              resolvedSrc = new URL(src, document.baseURI).href;
            } catch (_) {
              /* keep raw src */
            }

            const wireAnimation = (animation) => {
              this.animations.set(el, {
                animation,
                speed,
                framesIn,
                framesLoop,
                fullMode,
                hasPlayedIn: false,
                isLooping: false,
                isPaused: false,
                currentFrame: framesIn.start,
                isStaticMode: false,
              });

              if (!fullMode && this.observer) {
                this.observer.observe(el);
              }

              animation.addEventListener("DOMLoaded", () => {
                //console.log('[LottieDebug] Animation DOM loaded:', src);
                const d = this.animations.get(el);
                if (!d) return;

                animation.setSpeed(speed);

                if (d.fullMode) {
                  let last = 0;
                  if (typeof animation.totalFrames === "number" && animation.totalFrames > 0) {
                    last = Math.max(0, Math.floor(animation.totalFrames) - 1);
                  } else if (animation.animationData && typeof animation.animationData.op === "number") {
                    const ad = animation.animationData;
                    const ip = typeof ad.ip === "number" ? ad.ip : 0;
                    last = Math.max(0, Math.floor(ad.op) - Math.floor(ip) - 1);
                  }
                  d.framesIn = { start: 0, end: last };
                  d.framesLoop = { start: 0, end: last };
                  if (this.observer) this.observer.observe(el);
                }

                // this.updateThemeColors(el);

                if (this.prefersReducedMotion) {
                  //console.log('[LottieDebug] Setting static mode due to reduced motion preference');
                  this.setStaticMode(el);
                  return;
                }

                // double-rAF to let layout/fonts settle, then kick if visible
                requestAnimationFrame(() => {
                  requestAnimationFrame(() => {
                    if (this.isInViewport(el, 0.1)) this.handleIntersection(el);
                  });
                });
              });

              animation.addEventListener("complete", () => {
                //console.log('[LottieDebug] Animation complete:', src);
                this.handleAnimationComplete(el);
              });

              animation.addEventListener("enterFrame", () => {
                const d = this.animations.get(el);
                if (d) d.currentFrame = animation.currentFrame;
              });

              animation.addEventListener("data_failed", () => {
                console.error("[lottie] 数据加载失败:", resolvedSrc);
              });
            };

            const loadViaPath = () => {
              const animation = lottie.loadAnimation({
                container: el,
                renderer: "svg",
                loop: false,
                autoplay: false,
                path: resolvedSrc,
                rendererSettings: { preserveAspectRatio: "xMidYMid meet" },
              });
              wireAnimation(animation);
            };

            // 相对路径先按当前页面 URL 解析；优先 fetch+json 再交给 lottie，避免 path+XHR 在部分环境下解析失败
            const tryFetch =
              typeof fetch === "function" &&
              !/^data:/i.test(resolvedSrc) &&
              !/^blob:/i.test(resolvedSrc);

            if (tryFetch) {
              fetch(resolvedSrc, { credentials: "same-origin" })
                .then((res) => {
                  if (!res.ok) throw new Error(String(res.status));
                  return res.json();
                })
                .then((animationData) => {
                  const animation = lottie.loadAnimation({
                    container: el,
                    renderer: "svg",
                    loop: false,
                    autoplay: false,
                    animationData,
                    rendererSettings: { preserveAspectRatio: "xMidYMid meet" },
                  });
                  wireAnimation(animation);
                })
                .catch((err) => {
                  console.warn("[lottie] fetch 未成功，改用 path 加载:", resolvedSrc, err);
                  loadViaPath();
                });
            } else {
              loadViaPath();
            }
          }

          // ---------- visibility helpers ----------
          isInViewport(el, minRatio = 0.1) {
            const r = el.getBoundingClientRect();
            const vpH = window.innerHeight || document.documentElement.clientHeight;
            const vpW = window.innerWidth || document.documentElement.clientWidth;
            const visibleW = Math.max(0, Math.min(r.right, vpW) - Math.max(r.left, 0));
            const visibleH = Math.max(0, Math.min(r.bottom, vpH) - Math.max(r.top, 0));
            const visibleArea = visibleW * visibleH;
            const elArea = Math.max(1, r.width * r.height);
            const ratio = visibleArea / elArea;
            return ratio >= minRatio;
          }

          parseFrames(s) {
            if (!s) return null;
            const parts = String(s)
              .split(",")
              .map((v) => parseInt(v.trim(), 10));
            if (parts.length !== 2 || parts.some(isNaN)) {
              //console.warn('[LottieDebug] Invalid frame format:', s);
              return null;
            }
            return { start: parts[0], end: parts[1] };
          }

          // ---------- IO handlers ----------
          handleIntersection(el) {
            const d = this.animations.get(el);
            if (!d) return;

            //console.log("[LottieDebug] Handling intersection for:", el.dataset.lottieSrc);

            if (this.prefersReducedMotion) {
              //console.log('[LottieDebug] Setting static mode (reduced motion)');
              this.setStaticMode(el);
              return;
            }
            if (d.isPaused) {
              //console.log('[LottieDebug] Resuming paused animation');
              this.resumeAnimation(el);
              return;
            }
            if (!d.hasPlayedIn) {
              //console.log('[LottieDebug] Playing intro animation');
              this.playIntroAnimation(el);
            }
          }

          handleExitIntersection(el) {
            const d = this.animations.get(el);
            if (!d) return;
            //console.log('[LottieDebug] Element exited viewport:', el.dataset.lottieSrc);
            this.pauseAnimation(el);
          }

          // ---------- playback ----------
          setStaticMode(el) {
            const d = this.animations.get(el);
            if (!d) return;
            //console.log('[LottieDebug] Setting static mode:', el.dataset.lottieSrc);
            d.animation.stop();
            d.animation.goToAndStop(d.framesLoop.start, true);
            d.isStaticMode = true;
            d.hasPlayedIn = true;
            d.isPaused = false;
            d.isLooping = false;
          }

          playIntroAnimation(el) {
            const d = this.animations.get(el);
            if (!d) return;
            //console.log('[LottieDebug] Playing intro animation:', el.dataset.lottieSrc, d.framesIn);
            d.animation.loop = false;
            d.animation.goToAndStop(d.framesIn.start, true);
            d.animation.playSegments([d.framesIn.start, d.framesIn.end], true);
            d.hasPlayedIn = true;
            d.isPaused = false;
          }

          handleAnimationComplete(el) {
            const d = this.animations.get(el);
            if (!d) return;
            //console.log('[LottieDebug] Animation complete. Starting loop:', d.hasPlayedIn, d.isLooping, d.isStaticMode);
            if (d.hasPlayedIn && !d.isLooping && !d.isStaticMode) {
              this.startLoopAnimation(el);
            }
          }

          startLoopAnimation(el) {
            const d = this.animations.get(el);
            if (!d) return;
            //console.log('[LottieDebug] Starting loop animation:', el.dataset.lottieSrc, d.framesLoop);
            d.animation.loop = true;
            d.isLooping = true;
            d.isPaused = false;
            d.animation.goToAndStop(d.framesLoop.start, true);
            d.animation.playSegments([d.framesLoop.start, d.framesLoop.end], true);
          }

          pauseAnimation(el) {
            const d = this.animations.get(el);
            if (!d || d.isPaused) return;
            //console.log('[LottieDebug] Pausing animation:', el.dataset.lottieSrc);
            d.animation.pause();
            d.isPaused = true;
          }

          resumeAnimation(el) {
            const d = this.animations.get(el);
            if (!d || !d.isPaused) return;
            //console.log('[LottieDebug] Resuming animation:', el.dataset.lottieSrc);
            d.animation.play();
            d.isPaused = false;
          }

          resetAnimation(el) {
            const d = this.animations.get(el);
            if (!d) return;
            //console.log('[LottieDebug] Resetting animation:', el.dataset.lottieSrc);
            d.animation.stop();
            d.animation.goToAndStop(d.framesIn.start, true);
            d.hasPlayedIn = false;
            d.isLooping = false;
            d.isPaused = false;
            d.currentFrame = d.framesIn.start;
            d.isStaticMode = false;
          }

          destroyAnimation(el) {
            const d = this.animations.get(el);
            if (!d) return;
            //console.log('[LottieDebug] Destroying animation:', el.dataset.lottieSrc);
            d.animation.destroy();
            this.animations.delete(el);
            if (el.dataset) delete el.dataset.lottieInit;
          }

          pauseAll() {
            //console.log('[LottieDebug] Pausing all animations');
            this.animations.forEach((d, el) => {
              if (!d.isStaticMode) this.pauseAnimation(el);
            });
          }

          resumeAll() {
            //console.log('[LottieDebug] Resuming all animations');
            this.animations.forEach((d, el) => {
              if (d.isPaused && !d.isStaticMode) this.resumeAnimation(el);
            });
          }

          // ---------- theme overrides ----------
          injectThemeCSS() {
            if (document.getElementById("lottie-theme-override")) {
              //console.log("[LottieDebug] Theme CSS already injected");
              return;
            }
            //console.log('[LottieDebug] Injecting theme CSS');
            const style = document.createElement("style");
            style.id = "lottie-theme-override";
            style.textContent = `
            .heroes_lottie_wrap [fill="rgb(19,19,20)"],
            .heroes_lottie_wrap [fill="rgb(19, 19, 20)"],
            .heroes_lottie_wrap [fill="#131314"] {
              fill: var(--_theme---foreground-primary) !important;
            }
            .heroes_lottie_wrap [fill="rgb(217,119,87)"],
            .heroes_lottie_wrap [fill="rgb(217, 119, 87)"],
            .heroes_lottie_wrap [fill="#d97757"] {
              fill: var(--_theme---heroes-accent) !important;
            }
          `;
            document.head.appendChild(style);
          }

          updateThemeColors(container) {
            //console.log('[LottieDebug] Updating theme colors for:', container);
            const all = container.querySelectorAll("*");
            const swapMap = new Map([
              ["#131314", "var(--_theme---foreground-primary)"],
              ["rgb(19, 19, 20)", "var(--_theme---foreground-primary)"],
              ["rgb(19,19,20)", "var(--_theme---foreground-primary)"],
              ["#d97757", "var(--_theme---heroes-accent)"],
              ["rgb(217, 119, 87)", "var(--_theme---heroes-accent)"],
              ["rgb(217,119,87)", "var(--_theme---heroes-accent)"],
            ]);
            let swapCount = 0;
            all.forEach((node) => {
              const fill = node.getAttribute("fill");
              if (fill && swapMap.has(fill)) {
                node.setAttribute("fill", swapMap.get(fill));
                swapCount++;
              }
              const style = node.getAttribute("style");
              if (style && style.includes("fill")) {
                let updated = style;
                swapMap.forEach((v, k) => {
                  const re = new RegExp(`fill:\\s*${k.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")}`, "gi");
                  updated = updated.replace(re, `fill:${v}`);
                });
                if (updated !== style) {
                  node.setAttribute("style", updated);
                  swapCount++;
                }
              }
            });
            container.querySelectorAll("style").forEach((s) => {
              if (!s.textContent) return;
              let css = s.textContent,
                changed = false;
              swapMap.forEach((v, k) => {
                const before = css;
                css = css.replace(new RegExp(k.replace(/[.*+?^${}()|[\]\\]/g, "\\$&"), "g"), v);
                if (css !== before) changed = true;
              });
              if (changed) {
                s.textContent = css;
                swapCount++;
              }
            });
            //console.log('[LottieDebug] Updated', swapCount, 'color references');
          }
        }

        // ---- boot per page: handle DOMContentLoaded, and bfcache via pageshow ----
        const controller = new LottieScrollController();

        function boot() {
          //console.log("[LottieDebug] Booting controller");
          controller.mount(document);
        }

        function cleanup() {
          //console.log('[LottieDebug] Cleaning up controller');
          controller.unmount(document);
        }

        // Standard first load
        if (document.readyState === "loading") {
          //console.log('[LottieDebug] Document still loading, waiting for DOMContentLoaded');
          document.addEventListener("DOMContentLoaded", boot, { once: true });
        } else {
          //console.log('[LottieDebug] Document already loaded, booting immediately');
          boot();
        }

        // Handle bfcache / back-forward navigations (no DOMContentLoaded fired)
        window.addEventListener("pageshow", (e) => {
          // If page was restored from bfcache, re-mount to re-wire IO and kicks
          if (e.persisted) {
            //console.log('[LottieDebug] Page restored from bfcache, re-mounting');
            cleanup();
            boot();
          }
        });
        // Optional: clean up before unload (good hygiene; not required)
        window.addEventListener("pagehide", () => {
          //console.log('[LottieDebug] Page hiding, cleaning up');
          cleanup();
        });

        // Expose for manual debugging if needed
        window.lottieController = controller;
        //console.log('[LottieDebug] Controller exposed on window.lottieController');
      })();
  } catch (error) {
    console.error('[scripts.js] 脚本区块 8 执行失败:', error);
  }
})();
/* ===== 脚本区块 9:来自 inline-script-9.js ===== */
;(function () {
  try {
    gsap.registerPlugin(TextPlugin,SplitText,ScrollTrigger);
  } catch (error) {
    console.error('[scripts.js] 脚本区块 9 执行失败:', error);
  }
})();
/* ===== 脚本区块 10:来自 inline-script-10.js ===== */
;(function () {
  try {
    // 文本逐词入场动画:
    // - 目标:避免首屏未处理前出现"整段闪现"(FOUC)
    // - 手段:先临时隐藏目标文本,待拆词和观察器绑定完成后再恢复显示
    // - 注意:这里使用 document.write 是为了尽早注入隐藏样式,优先级高于后续渲染
      document.write('<style id="word-animation-fouc">' + "h1:not(.no-animate), .u-display-xxl:not(.no-animate), .u-display-xl:not(.no-animate), .u-animated-text { opacity: 0 !important; }" + "</style>");

      document.addEventListener("DOMContentLoaded", function () {
        // Configuration options
        const CONFIG = {
          selector: "h1:not(.no-animate), .u-display-xxl:not(.no-animate), .u-display-xl:not(.no-animate), .u-animated-text",
          minDelay: 100,
          maxDelay: 500,
          duration: 800,
          easing: "cubic-bezier(0.16, 1, 0.3, 1)",
          translateY: 24,
          threshold: 0.2,
        };

        // Add animation styles
        const style = document.createElement("style");
        style.textContent = `
        .animate-word {
          display: inline-block;
          opacity: 0;
          transform: translateY(${CONFIG.translateY}px);
          transition: opacity ${CONFIG.duration}ms ${CONFIG.easing},
                      transform ${CONFIG.duration}ms ${CONFIG.easing};
          will-change: opacity, transform;
        }
        .animate-space {
          display: inline;
          opacity: 0;
        }
        span.animate-word {
          text-decoration: inherit;
        }
        .word-animation-processed {
          opacity: 1 !important;
        }
        @media (prefers-reduced-motion: reduce) {
          .animate-word {
            transition: none !important;
            opacity: 1 !important;
            transform: translateY(0) !important;
          }
        }
        `;
        document.head.appendChild(style);

        // Find all matching elements
        const elements = document.querySelectorAll(CONFIG.selector);

        elements.forEach((element) => {
          if (element.getAttribute("aria-hidden") === "true") return;

          // Create a clone for accessibility
          const srOnly = document.createElement("span");
          srOnly.className = "u-sr-only";
          srOnly.innerHTML = element.innerHTML;

          // Get and store the original HTML
          const originalHTML = element.innerHTML;

          // 将富文本递归拆分为"词 + 空白":
          // - 文本节点:按非空白片段拆词并包裹 span,生成随机延时
          // - 元素节点:保留原有标签层级与语义(如 <em>/<strong>/<a>)
          // 这样既能做逐词动画,又不破坏原 DOM 结构和样式继承。
          function wrapWordsInHTML(html) {
            const temp = document.createElement("div");
            temp.innerHTML = html;

            function processNode(node) {
              if (node.nodeType === Node.TEXT_NODE) {
                const text = node.textContent;
                if (!text.trim()) return document.createTextNode(text);

                const fragment = document.createDocumentFragment();
                const regex = /\S+/g;
                let lastIndex = 0;
                let match;

                while ((match = regex.exec(text)) !== null) {
                  // Add whitespace before the word
                  if (match.index > lastIndex) {
                    const spaceSpan = document.createElement("span");
                    spaceSpan.textContent = text.substring(lastIndex, match.index);
                    spaceSpan.className = "animate-space";
                    fragment.appendChild(spaceSpan);
                  }

                  // Add the word with animation
                  const wordSpan = document.createElement("span");
                  wordSpan.textContent = match[0];
                  wordSpan.className = "animate-word";
                  wordSpan.style.transitionDelay = `${Math.random() * (CONFIG.maxDelay - CONFIG.minDelay) + CONFIG.minDelay}ms`;
                  fragment.appendChild(wordSpan);

                  lastIndex = match.index + match[0].length;
                }

                // Add trailing whitespace
                if (lastIndex < text.length) {
                  const spaceSpan = document.createElement("span");
                  spaceSpan.textContent = text.substring(lastIndex);
                  spaceSpan.className = "animate-space";
                  fragment.appendChild(spaceSpan);
                }

                return fragment;
              } else if (node.nodeType === Node.ELEMENT_NODE) {
                const clone = node.cloneNode(false);
                Array.from(node.childNodes).forEach((child) => {
                  clone.appendChild(processNode(child));
                });
                return clone;
              }
              return node.cloneNode(true);
            }

            const fragment = document.createDocumentFragment();
            Array.from(temp.childNodes).forEach((node) => {
              fragment.appendChild(processNode(node));
            });
            return fragment;
          }

          // Process the element's HTML
          const processedContent = wrapWordsInHTML(originalHTML);
          element.innerHTML = "";
          element.appendChild(srOnly);
          element.appendChild(processedContent);

          // Mark as processed and make visible
          element.classList.add("word-animation-processed");

          // 仅当元素进入视口后才触发动画:
          // - 首屏外内容不提前执行动画,减少不必要计算
          // - 每个元素只触发一次,触发后 disconnect 对应观察器
          const observer = new IntersectionObserver(
            (entries, observer) => {
              entries.forEach((entry) => {
                if (entry.isIntersecting) {
                  requestAnimationFrame(() => {
                    const wordElements = element.querySelectorAll(".animate-word");
                    const spaceElements = element.querySelectorAll(".animate-space");

                    wordElements.forEach((word) => {
                      word.style.opacity = "1";
                      word.style.transform = "translateY(0)";
                    });

                    spaceElements.forEach((space) => {
                      space.style.opacity = "1";
                    });
                  });
                  observer.disconnect();
                }
              });
            },
            {
              threshold: CONFIG.threshold,
            }
          );

          observer.observe(element);
        });

        // Remove the FOUC prevention style after processing
        const foucStyle = document.getElementById("word-animation-fouc");
        if (foucStyle) {
          foucStyle.remove();
        }
      });
  } catch (error) {
    console.error('[scripts.js] 脚本区块 10 执行失败:', error);
  }
})();
/* ===== 脚本区块 11:来自 inline-script-11.js ===== */
;(function () {
  try {
    // 文本轮播动画(data-rotate):
    // - 通过逗号分隔的候选文案进行轮换
    // - 使用 exit/enter class 做轻量位移动画
    // - 对 prefers-reduced-motion 自动降级为无动画
    document.addEventListener("DOMContentLoaded", function () {
        // Configuration for rotating text
        const ROTATE_CONFIG = {
          selector: "[data-rotate]",
          interval: 3000, // 3 seconds between rotations
          duration: 500, // Transition duration
          easing: "cubic-bezier(0.16, 1, 0.3, 1)",
          translateY: 16,
        };

        // Add rotating text styles
        const rotateStyle = document.createElement("style");
        rotateStyle.textContent = `
        .rotating-text {
          position: relative;
          display: inline-block;
          vertical-align: baseline;
        }
        .rotating-text-item {
          display: inline-block;
          opacity: 1;
          transform: translateY(0);
          transition: opacity ${ROTATE_CONFIG.duration}ms ${ROTATE_CONFIG.easing},
                      transform ${ROTATE_CONFIG.duration}ms ${ROTATE_CONFIG.easing};
        }
        .rotating-text-item.exit {
          opacity: 0;
          transform: translateY(-${ROTATE_CONFIG.translateY}px);
        }
        .rotating-text-item.enter {
          opacity: 0;
          transform: translateY(${ROTATE_CONFIG.translateY}px);
        }
        @media (prefers-reduced-motion: reduce) {
          .rotating-text-item {
            transition: none !important;
            opacity: 1 !important;
            transform: translateY(0) !important;
          }
        }
      `;
        document.head.appendChild(rotateStyle);

        // Find all elements with data-rotate attribute
        const rotatingElements = document.querySelectorAll(ROTATE_CONFIG.selector);

        rotatingElements.forEach((element) => {
          const rotateData = element.getAttribute("data-rotate");
          if (!rotateData) return;

          // Parse rotation options
          const options = rotateData
            .split(",")
            .map((opt) => opt.trim())
            .filter((opt) => opt.length > 0);

          if (options.length <= 1) return;

          // Store original content and setup
          const originalText = element.textContent.trim();
          element.classList.add("rotating-text");

          // Create text container
          const textSpan = document.createElement("span");
          textSpan.className = "rotating-text-item";
          textSpan.textContent = originalText;
          element.innerHTML = "";
          element.appendChild(textSpan);

          // Start rotation after a delay
          let currentIndex = 0;

          // Find the starting index (if original text matches one of the options)
          const startIndex = options.indexOf(originalText);
          if (startIndex !== -1) {
            currentIndex = startIndex;
          }

          // 单次轮播流程:
          // 1) 当前文案先执行 exit
          // 2) 半个过渡时长后替换文案并打上 enter
          // 3) 下一帧移除 enter 进入自然状态,形成连续切换感
          function rotateText() {
            const currentSpan = element.querySelector(".rotating-text-item");
            const nextIndex = (currentIndex + 1) % options.length;
            const nextText = options[nextIndex];

            // Exit animation
            currentSpan.classList.add("exit");

            setTimeout(() => {
              // Change text and prepare for enter animation
              currentSpan.textContent = nextText;
              currentSpan.classList.remove("exit");
              currentSpan.classList.add("enter");

              // Enter animation
              requestAnimationFrame(() => {
                currentSpan.classList.remove("enter");
              });

              currentIndex = nextIndex;
            }, ROTATE_CONFIG.duration / 2);
          }

          // Start rotation interval
          const rotationInterval = setInterval(rotateText, ROTATE_CONFIG.interval);

          // Store interval for potential cleanup
          element._rotationInterval = rotationInterval;
        });
      });
  } catch (error) {
    console.error('[scripts.js] 脚本区块 11 执行失败:', error);
  }
})();
/* ===== 脚本区块 12:来自 inline-script-12.js ===== */
;(function () {
  try {
    // 原生 <video> 可见性驱动播放:
    // - 进入视口自动播放,离开视口自动暂停
    // - 主要用于提升首屏外视频的性能与电量表现
    // - 若自动播放被浏览器策略拦截,降级为静音后重试
    document.addEventListener("DOMContentLoaded", function () {
        const videos = document.querySelectorAll("video");
        if (!videos.length) return;

        const options = {
          root: null,
          rootMargin: "0px",
          threshold: 0.5,
        };

        // 观察阈值 0.5:至少一半进入视口才触发播放,减少"擦边触发"抖动
        const observer = new IntersectionObserver((entries) => {
          entries.forEach((entry) => {
            const video = entry.target;

            if (entry.isIntersecting) {
              if (video.paused && video.readyState >= 2) {
                video.play().catch((e) => {
                  console.warn("Auto-play prevented:", e);
                  video.muted = true;
                  video.play().catch(() => {});
                });
              }
            } else {
              if (!video.paused) {
                video.pause();
              }
            }
          });
        }, options);

        videos.forEach((video) => {
          video.setAttribute("playsinline", "");
          video.setAttribute("data-autoplay-when-visible", "true");
          observer.observe(video);

          video.addEventListener(
            "loadeddata",
            function () {
              if (video.getAttribute("data-autoplay-when-visible") === "true") {
                observer.unobserve(video);
                observer.observe(video);
              }
            },
            { once: true }
          );
        });

        window.addEventListener("beforeunload", () => observer.disconnect());
      });
  } catch (error) {
    console.error('[scripts.js] 脚本区块 12 执行失败:', error);
  }
})();
/* ===== 脚本区块 13:来自 inline-script-13.js ===== */
;(function () {
  try {
    // 自定义元素 <custom-video-player>:
    // - 延迟创建 YouTube iframe(点击后再创建),避免首屏加载多个 iframe
    // - 支持缩略图懒加载、键盘可访问性、播放状态广播
    // - 统一封装视频参数,便于后续集中调整播放策略
    (function () {
        "use strict";

        class CustomYouTubePlayer extends HTMLElement {
          constructor() {
            super();
            this.isPlaying = false;
            this.observer = null;
          }

          // 元素挂载后初始化:
          // 1) 绑定交互事件(点击/键盘)
          // 2) 处理缩略图懒加载
          // 3) 注入组件基础样式(作用域在当前自定义元素内部)
          connectedCallback() {
            this.setupEventListeners();
            this.setupLazyLoading();
            this.initializeBaseStyles();
          }

          disconnectedCallback() {
            if (this.observer) {
              this.observer.disconnect();
            }
          }

          initializeBaseStyles() {
            const style = document.createElement("style");
            style.textContent = `
            .video_player_iframe_container {
              position: absolute;
              top: 0;
              left: 0;
              width: 100%;
              height: 100%;
              display: none;
            }
            .video_player_iframe_container.active {
              display: block;
            }
            .sr-only {
              position: absolute;
              width: 1px;
              height: 1px;
              padding: 0;
              margin: -1px;
              overflow: hidden;
              clip: rect(0, 0, 0, 0);
              white-space: nowrap;
              border: 0;
            }
            .video_player_thumbnail {
              display: flex !important;
              position: absolute;
              top: 0;
              left: 0;
              width: 100%;
              height: 100%;
              background: #000;
            }
            .video_player_play_btn {
              position: absolute !important;
              top: 50% !important;
              left: 50% !important;
              transform: translate(-50%, -50%) !important;
              z-index: 10 !important;
            }
          `;
            this.appendChild(style);
          }

          getBooleanValue(attributeName) {
            const value = this.getAttribute(attributeName);
            return value === "true" || value === "1";
          }

          get videoId() {
            return this.getAttribute("video-id") || "";
          }

          get title() {
            return this.getAttribute("title") || "Video Player";
          }

          get thumbnail() {
            // Check all possible thumbnail attribute names
            const customThumbnail = this.getAttribute("thumbnail") || this.getAttribute("image-thumbnail") || this.getAttribute("thumbnail-image");

            // Only use custom thumbnail if it exists and is not empty
            if (customThumbnail && customThumbnail.trim() !== "" && customThumbnail.trim() !== "null") {
              return customThumbnail.trim();
            }

            // Fallback to YouTube sddefault thumbnail
            return `https://img.youtube.com/vi/${this.videoId}/sddefault.jpg`;
          }

          get muted() {
            return this.getBooleanValue("muted");
          }

          get autoplay() {
            return this.getBooleanValue("autoplay");
          }

          get lazy() {
            return this.getBooleanValue("lazy");
          }

          setupEventListeners() {
            const thumbnail = this.querySelector(".video_player_thumbnail");
            const playBtn = this.querySelector(".video_player_play_btn");

            if (playBtn) {
              playBtn.addEventListener("click", (e) => {
                e.preventDefault();
                e.stopPropagation();
                this.playVideo();
              });
              playBtn.setAttribute("aria-label", "Play video");
            }

            if (thumbnail) {
              thumbnail.addEventListener("click", (e) => {
                if (e.target !== playBtn) {
                  this.playVideo();
                }
              });

              thumbnail.addEventListener("keydown", (e) => {
                if (e.key === "Enter" || e.key === " ") {
                  e.preventDefault();
                  this.playVideo();
                }
              });

              thumbnail.setAttribute("role", "button");
              thumbnail.setAttribute("tabindex", "0");
              thumbnail.setAttribute("aria-label", `Play video: ${this.title}`);
            }
          }

          // 缩略图懒加载策略:
          // - lazy=true 时先放 1x1 占位图,进入视口后再加载真实缩略图
          // - 非 lazy 场景直接加载,保证视觉立即可用
          setupLazyLoading() {
            const thumbnailImg = this.querySelector(".video_player_thumbnail img");

            if (this.lazy && thumbnailImg) {
              // For lazy loading, initially set to transparent pixel
              thumbnailImg.src = "data:image/gif;base64,R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7";

              this.observer = new IntersectionObserver(
                (entries) => {
                  entries.forEach((entry) => {
                    if (entry.isIntersecting) {
                      this.loadThumbnail(thumbnailImg);
                      this.observer.disconnect();
                    }
                  });
                },
                { rootMargin: "50px" }
              );

              this.observer.observe(this);
            } else if (thumbnailImg) {
              this.loadThumbnail(thumbnailImg);
            }
          }

          loadThumbnail(img) {
            const thumbnailUrl = this.thumbnail;

            // Only update src if we have a valid thumbnail URL
            if (thumbnailUrl) {
              img.src = thumbnailUrl;
              img.alt = `Video thumbnail: ${this.title}`;
              img.loading = "lazy";
            }
          }

          // 点击播放时才创建 iframe,减少初始网络与主线程开销。
          // 同时隐藏缩略图层,切换到实际播放器容器。
          playVideo() {
            if (this.isPlaying) return;

            const iframeContainer = this.querySelector(".video_player_iframe_container");
            const thumbnail = this.querySelector(".video_player_thumbnail");
            const playBtn = this.querySelector(".video_player_play_btn");

            if (!iframeContainer) return;

            const iframe = document.createElement("iframe");
            iframe.className = "video_player_iframe";
            iframe.src = this.buildIframeSrc();
            iframe.title = this.title;
            iframe.frameBorder = "0";
            iframe.allow = "accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture";
            iframe.allowFullscreen = true;
            iframe.style.cssText = "position:absolute;top:0;left:0;width:100%;height:100%;";

            iframeContainer.innerHTML = "";
            iframeContainer.appendChild(iframe);
            iframeContainer.classList.add("active");

            if (thumbnail) thumbnail.style.display = "none";
            if (playBtn) playBtn.style.display = "none";

            this.isPlaying = true;

            this.dispatchEvent(
              new CustomEvent("videoPlaying", {
                bubbles: true,
                detail: { videoId: this.videoId },
              })
            );
          }

          // 统一拼装 YouTube 参数,避免散落在模板中的"魔法字符串"。
          buildIframeSrc() {
            const params = new URLSearchParams({
              autoplay: "1",
              mute: this.muted ? "1" : "0",
              modestbranding: "1",
              rel: "0",
              showinfo: "0",
              iv_load_policy: "3",
              enablejsapi: "1",
              controls: "1", // Changed from '0' to '1' to show controls
              fs: "1", // Changed from '0' to '1' to allow fullscreen
            });

            return `https://www.youtube-nocookie.com/embed/${this.videoId}?${params.toString()}`;
          }

          updateVideo(videoId, title, thumbnailUrl) {
            this.setAttribute("video-id", videoId);
            this.setAttribute("title", title || "Video Player");

            // Update thumbnail attribute if provided, otherwise remove it to use YouTube default
            if (thumbnailUrl && thumbnailUrl.trim() !== "" && thumbnailUrl.trim() !== "null") {
              this.setAttribute("thumbnail", thumbnailUrl);
            } else {
              this.removeAttribute("thumbnail");
            }

            const thumbnailImg = this.querySelector(".video_player_thumbnail img");
            if (thumbnailImg) {
              // Use the thumbnail getter which will check for custom thumbnail first
              this.loadThumbnail(thumbnailImg);
            }

            // Reset player state
            this.isPlaying = false;
            const iframeContainer = this.querySelector(".video_player_iframe_container");
            if (iframeContainer) {
              iframeContainer.classList.remove("active");
              iframeContainer.innerHTML = "";
            }

            const thumbnail = this.querySelector(".video_player_thumbnail");
            const playBtn = this.querySelector(".video_player_play_btn");
            if (thumbnail) {
              thumbnail.style.display = "";
            }
            if (playBtn) {
              playBtn.style.display = "";
            }
          }
        }

        customElements.define("custom-video-player", CustomYouTubePlayer);
      })();
  } catch (error) {
    console.error('[scripts.js] 脚本区块 13 执行失败:', error);
  }
})();
