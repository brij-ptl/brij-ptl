import { useEffect, type ReactNode } from 'react';
import { createRoot } from 'react-dom/client';
import NeuralScene from './NeuralScene';
import './style.css';

const GH = 'https://github.com/brij-ptl';

const contactLinks = [
  { label: 'GitHub', href: GH },
  { label: 'LinkedIn', href: 'https://www.linkedin.com/in/brij-patel-6478b732a' },
  { label: 'Email', href: 'mailto:brijpatel.270@gmail.com' },
  { label: 'LeetCode', href: 'https://leetcode.com/u/brijptl/' },
  { label: 'CodeChef', href: 'https://www.codechef.com/users/brijptl' },
];

const navItems = [
  { id: 'about', label: 'About' },
  { id: 'projects', label: 'Projects' },
  { id: 'skills', label: 'Skills' },
  { id: 'learning', label: 'Learning' },
  { id: 'activity', label: 'Activity' },
  { id: 'contact', label: 'Contact' },
];

interface Project {
  name: string;
  repo: string;
  badge: string;
  summary: string;
  stack: string;
  note: string;
}

const projects: Project[] = [
  {
    name: 'Nidaan+',
    repo: 'AI_MDP',
    badge: 'Team project',
    summary:
      'AI-enabled healthcare risk-screening platform with report OCR and 16 disease modules. My contributions: admin panel features, rule-based symptom checker, dashboard, and history screens.',
    stack: 'Python · FastAPI · scikit-learn · SHAP · Next.js · TypeScript',
    note: '3 modules use public datasets; 13 use synthetic demo data. Not clinically validated.',
  },
  {
    name: 'MediSphere',
    repo: 'MediSphere',
    badge: 'In development',
    summary:
      'Modular healthcare platform separating ML components from API services, with booking workflows, inventory, and payment-related functionality.',
    stack: 'FastAPI · PostgreSQL · SQLAlchemy · Next.js · Docker',
    note: 'Training pipeline is written; disease models have not yet been trained.',
  },
  {
    name: 'Medical Disease Prediction',
    repo: 'CodeAlpha_DiseasePredictionFromMedicalData',
    badge: 'Learning build',
    summary:
      'Machine learning application for breast cancer, diabetes, and heart disease classification with training scripts, FastAPI endpoints, and a web interface.',
    stack: 'Python · scikit-learn · FastAPI · HTML · CSS · JavaScript',
    note: 'Learning project on public datasets. Not a diagnostic tool.',
  },
  {
    name: 'NudgiFi',
    repo: 'nudgifi-task1-ba-g1',
    badge: 'In progress',
    summary:
      'Group study on human activity recognition from smartphone motion sensor data (WISDM): window-length comparison, tree-based models, and evaluation on unseen people.',
    stack: 'Python · WISDM Dataset · Human Activity Recognition',
    note: 'Active group project. No performance results reported yet.',
  },
];

const skillGroups = [
  { category: 'Programming', items: ['Python', 'C++', 'SQL', 'TypeScript'] },
  { category: 'Data', items: ['NumPy', 'Pandas'] },
  { category: 'Machine Learning', items: ['scikit-learn', 'XGBoost', 'SHAP'] },
  { category: 'Visualization', items: ['Matplotlib', 'Seaborn'] },
  { category: 'Backend', items: ['FastAPI', 'SQLAlchemy'] },
  { category: 'Database', items: ['PostgreSQL'] },
  { category: 'Tools', items: ['Git', 'GitHub', 'Docker', 'Jupyter'] },
];

const learningTopics = [
  'Deep Learning',
  'NLP',
  'Transformers',
  'LLM Applications',
  'Agentic AI',
];

function Section({ id, eyebrow, title, children }: { id: string; eyebrow: string; title: string; children: ReactNode }) {
  return (
    <section id={id} className="section reveal">
      <p className="eyebrow">{eyebrow}</p>
      <h2>{title}</h2>
      {children}
    </section>
  );
}

function LinksRow() {
  return (
    <div className="links">
      {contactLinks.map(({ label, href }) => (
        <a key={label} href={href} target={href.startsWith('http') ? '_blank' : undefined} rel={href.startsWith('http') ? 'noreferrer' : undefined}>
          {label}
        </a>
      ))}
    </div>
  );
}

function App() {
  useEffect(() => {
    const io = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            entry.target.classList.add('in');
            io.unobserve(entry.target);
          }
        });
      },
      { threshold: 0.12 },
    );
    document.querySelectorAll('.reveal').forEach((node) => io.observe(node));
    return () => io.disconnect();
  }, []);

  return (
    <>
      <NeuralScene />
      <div className="scrim" aria-hidden="true" />

      <header className="topbar">
        <a className="brand" href="#top">
          brij-ptl
        </a>
        <nav aria-label="Primary">
          {navItems.map(({ id, label }) => (
            <a key={id} href={`#${id}`}>
              {label}
            </a>
          ))}
        </nav>
      </header>

      <main id="top">
        <section className="hero">
          <p className="eyebrow">AI Engineering · Machine Learning</p>
          <h1>Brij Patel</h1>
          <p className="hero-lead">
            Building practical machine learning applications in Python — from data preparation and modeling to FastAPI services and web interfaces.
          </p>
          <p className="hero-sub">
            Currently studying Deep Learning, NLP, Transformers, LLM applications, and Agentic AI.
          </p>
          <div className="cta-row">
            <a className="btn primary" href="#projects">
              View projects
            </a>
            <a className="btn ghost" href={GH} target="_blank" rel="noreferrer">
              GitHub profile
            </a>
          </div>
          <LinksRow />
        </section>

        <Section id="about" eyebrow="01 · Background" title="About">
          <div className="panel">
            <p>
              I build end-to-end machine learning applications in Python, connecting data preparation, model evaluation, backend APIs, and frontend interfaces. I focus on understanding the fundamentals behind how models work and shipping software that runs cleanly outside a notebook.
            </p>
          </div>
        </Section>

        <Section id="projects" eyebrow="02 · Work" title="Selected projects">
          <div className="project-grid">
            {projects.map((p) => (
              <article key={p.repo} className="card">
                <div className="card-head">
                  <h3>
                    <a href={`${GH}/${p.repo}`} target="_blank" rel="noreferrer">
                      {p.name}
                    </a>
                  </h3>
                  <span className="badge">{p.badge}</span>
                </div>
                <p>{p.summary}</p>
                <p className="tech">{p.stack}</p>
                <p className="note">{p.note}</p>
              </article>
            ))}
          </div>
          <p className="inline-note">
            I also maintain data structures and algorithms solutions in C++ inside{' '}
            <a href={`${GH}/Problem-Solving`} target="_blank" rel="noreferrer">
              Problem-Solving
            </a>
            .
          </p>
        </Section>

        <Section id="skills" eyebrow="03 · Stack" title="Technical skills">
          <div className="skills-grid">
            {skillGroups.map(({ category, items }) => (
              <div key={category} className="skill-card">
                <h3>{category}</h3>
                <div className="chip-row">
                  {items.map((item) => (
                    <span key={item} className="chip">
                      {item}
                    </span>
                  ))}
                </div>
              </div>
            ))}
          </div>
        </Section>

        <Section id="learning" eyebrow="04 · Direction" title="Current learning direction">
          <div className="panel">
            <p>
              My current focus is transitioning from classical ML applications toward modern neural and agentic systems — studying architectures and failure modes rather than only calling high-level APIs.
            </p>
            <div className="chip-row">
              {learningTopics.map((topic) => (
                <span key={topic} className="chip accent">
                  {topic}
                </span>
              ))}
            </div>
          </div>
        </Section>

        <Section id="philosophy" eyebrow="05 · Approach" title="Engineering philosophy">
          <div className="panel">
            <p>
              A metric means little until I know where the data came from, how it was split, and where the model fails. I prefer clear problem statements, honest limitations, clean API boundaries, and reproducible setups over inflated claims.
            </p>
          </div>
        </Section>

        <Section id="activity" eyebrow="06 · Open Source" title="GitHub activity">
          <div className="panel">
            <div className="graph">
              <img
                src="https://raw.githubusercontent.com/brij-ptl/brij-ptl/output/github-contribution-grid-snake-dark.svg"
                alt="GitHub contribution grid snake animation for brij-ptl"
                onError={(e) => {
                  e.currentTarget.style.display = 'none';
                }}
              />
            </div>
            <p className="note">
              Generated from GitHub&apos;s eligible contribution graph via GitHub Actions every 6 hours.{' '}
              <a href={GH} target="_blank" rel="noreferrer">
                View live profile on GitHub →
              </a>
            </p>
          </div>
        </Section>

        <Section id="contact" eyebrow="07 · Connect" title="Contact">
          <div className="panel">
            <p>
              Open to conversations about machine learning engineering, AI applications, and collaborative projects.
            </p>
            <LinksRow />
          </div>
        </Section>
      </main>

      <footer>
        <p>Brij Patel · Built with React, TypeScript, Vite &amp; Three.js</p>
      </footer>
    </>
  );
}

createRoot(document.getElementById('root')!).render(<App />);
