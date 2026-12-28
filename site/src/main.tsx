import { useEffect, type ReactNode } from 'react';
import { createRoot } from 'react-dom/client';
import NeuralScene from './NeuralScene';
import './style.css';

const GH = 'https://github.com/brij-ptl';
const links = [['GitHub', GH], ['LinkedIn', 'https://www.linkedin.com/in/brij-patel-6478b732a'],
  ['Email', 'mailto:brijpatel.270@gmail.com'], ['LeetCode', 'https://leetcode.com/u/brijptl/'],
  ['CodeChef', 'https://www.codechef.com/users/brijptl']];
const projects = [
  ['Nidaan+', 'AI_MDP', 'Healthcare risk-screening platform with report OCR and 16 disease modules. Team project: I worked on the admin panel, rule-based symptom checker, dashboard and history.', 'Python, FastAPI, scikit-learn, SHAP, Next.js, TypeScript', '3 modules use public datasets, 13 use synthetic demo data. Not clinically validated.'],
  ['MediSphere', 'MediSphere', 'Healthcare platform that separates ML code from API services, with booking, inventory and payment workflows.', 'FastAPI, PostgreSQL, SQLAlchemy, Next.js, Docker', 'Training pipeline written. Disease models not yet trained.'],
  ['Medical disease prediction', 'CodeAlpha_DiseasePredictionFromMedicalData', 'Breast cancer, diabetes and heart disease prediction: training scripts, API and web interface.', 'Python, scikit-learn, FastAPI, HTML, CSS, JavaScript', 'Learning project on public datasets. Not a diagnostic tool.'],
  ['NudgiFi', 'nudgifi-task1-ba-g1', 'Group study of activity recognition from phone motion (WISDM): window lengths, tree-based models, testing on unseen people.', 'Human activity recognition', 'Work in progress. No performance results yet.']];
const skills = [['Programming', 'Python, C++, SQL, TypeScript'], ['Data', 'NumPy, Pandas'],
  ['Machine learning', 'scikit-learn, XGBoost, SHAP'], ['Visualization', 'Matplotlib, Seaborn'],
  ['Backend and database', 'FastAPI, SQLAlchemy, PostgreSQL'], ['Tools', 'Git, GitHub, Docker, Jupyter']];

const Section = ({ id, title, children }: { id: string; title: string; children: ReactNode }) =>
  <section id={id} className="reveal"><h2>{title}</h2>{children}</section>;
const Links = () => <p className="links">{links.map(([n, u]) => <a key={n} href={u}>{n}</a>)}</p>;

function App() {
  useEffect(() => {
    const io = new IntersectionObserver(es => es.forEach(e => e.isIntersecting && e.target.classList.add('in')));
    document.querySelectorAll('.reveal').forEach(n => io.observe(n));
    return () => io.disconnect();
  }, []);
  return <>
    <NeuralScene />
    <nav>{['about', 'projects', 'toolkit', 'activity', 'contact'].map(s => <a key={s} href={`#${s}`}>{s[0].toUpperCase() + s.slice(1)}</a>)}</nav>
    <main>
      <header>
        <h1>Brij Patel</h1>
        <p className="role">AI engineering, machine learning, generative AI</p>
        <p>Building machine learning applications. Exploring deep learning and NLP, studying transformers, and learning LLMs and agentic AI.</p>
        <Links />
      </header>
      <Section id="about" title="About"><p>I build machine learning applications in Python, working across data preparation, model development, APIs and application interfaces.</p></Section>
      <Section id="projects" title="Selected projects">{projects.map(([n, repo, d, tech, note]) =>
        <article key={repo}><h3><a href={`${GH}/${repo}`}>{n}</a></h3><p>{d}</p><p className="tech">{tech}</p><p className="note">{note}</p></article>)}</Section>
      <Section id="toolkit" title="Technical toolkit"><dl>{skills.map(([k, v]) => <div key={k}><dt>{k}</dt><dd>{v}</dd></div>)}</dl></Section>
      <Section id="learning" title="Learning now"><p>Deep learning, NLP, transformers, LLM applications and agentic AI.</p></Section>
      <Section id="philosophy" title="How I work"><p>I value understanding the fundamentals behind a model and building systems that work beyond a notebook.</p></Section>
      <Section id="activity" title="GitHub activity">
        <div className="graph"><img src="https://raw.githubusercontent.com/brij-ptl/brij-ptl/output/snake-dark.svg" alt="Animated GitHub contribution graph"
          onError={e => { e.currentTarget.style.display = 'none'; }} /></div>
        <p><a href={GH}>See the live contribution graph on GitHub</a></p>
      </Section>
      <Section id="contact" title="Contact"><Links /></Section>
    </main>
  </>;
}
createRoot(document.getElementById('root')!).render(<App />);
