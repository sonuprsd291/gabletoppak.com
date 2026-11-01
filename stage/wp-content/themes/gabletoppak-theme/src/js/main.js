import '../css/main.css';

import { gsap } from 'gsap';
import { ScrollTrigger } from 'gsap/ScrollTrigger';
import { initSmoothScroll } from './modules/smooth-scroll';
import { prefersReducedMotion } from './utils/reduced-motion';

gsap.registerPlugin(ScrollTrigger);

document.addEventListener('DOMContentLoaded', () => {
	document.documentElement.classList.toggle('reduced-motion', prefersReducedMotion());
	initSmoothScroll();
});
