import Lenis from 'lenis';
import { gsap } from 'gsap';
import { ScrollTrigger } from 'gsap/ScrollTrigger';
import { prefersReducedMotion } from '../utils/reduced-motion';

/**
 * Wires Lenis' inertial scroll into GSAP's ticker so ScrollTrigger stays
 * in sync with the smoothed scroll position. Skipped entirely when the
 * user has requested reduced motion.
 */
export function initSmoothScroll() {
	if (prefersReducedMotion()) {
		return null;
	}

	const lenis = new Lenis({
		duration: 1.2,
		smoothWheel: true,
	});

	lenis.on('scroll', ScrollTrigger.update);

	gsap.ticker.add((time) => {
		lenis.raf(time * 1000);
	});
	gsap.ticker.lagSmoothing(0);

	return lenis;
}
