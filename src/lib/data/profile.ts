// Single source for the facts recruiters look for. The CV generator (scripts/cv/build_cv.py) reads the
// same profile.json and experiences.json, so the site and static/Nanda_Wijaya_Putra_CV.pdf can't drift apart.
import data from './profile.json';

export const profile = data;

/** Shown instead of a year count, so it never goes stale or rounds up. */
export const experienceSince = `since ${profile.careerStart}`;

/** "in/<slug>", for compact link labels. */
export const linkedinHandle = `in/${profile.links.linkedin.split('/in/')[1]}`;
