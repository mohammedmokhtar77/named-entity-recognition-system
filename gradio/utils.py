import os

# Collection of realistic sample sentences for user interaction
SAMPLE_SENTENCES = [
    [
        "Google was founded in September 1998 by Larry Page and Sergey Brin while they were Ph.D. students at Stanford University in California. They initially nicknamed the search engine 'BackRub'."
    ],
    [
        "Elon Musk, the founder of SpaceX and Tesla, announced that he intends to launch the Starship rocket from Boca Chica, Texas next month, marking a critical step for the Mars mission."
    ],
    [
        "The United Nations General Assembly, headquartered in New York City, held talks regarding climate change. Delegates from France, Germany, and Japan raised key concerns."
    ]
]

def get_hero_html():
    """
    Generates the premium SaaS-themed Hero header with project title,
    description, model badges, author info, and top-right social buttons.
    """
    return """
    <div class="hero-container">
        <div class="hero-header">
            <div class="hero-top-row">
                <div class="hero-brand">
                    <span class="hero-dot"></span>
                    <span>ENTERPRISE AI PORTAL</span>
                </div>
                <div class="hero-social-links">
                    <a href="https://github.com/mohammedmokhtar77" target="_blank" class="hero-social-btn github-link" title="GitHub">
                        <svg viewBox="0 0 24 24" width="14" height="14" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"><path d="M9 19c-5 1.5-5-2.5-7-3m14 6v-3.87a3.37 3.37 0 0 0-.94-2.61c3.14-.35 6.44-1.54 6.44-7A5.44 5.44 0 0 0 20 4.77 5.07 5.07 0 0 0 19.91 1S18.73.65 16 2.48a13.38 13.38 0 0 0-7 0C6.27.65 5.09 1 5.09 1A5.07 5.07 0 0 0 5 4.77a5.44 5.44 0 0 0-1.5 3.78c0 5.42 3.3 6.61 6.44 7A3.37 3.37 0 0 0 9 18.13V22"></path></svg>
                        <span>GitHub</span>
                    </a>
                    <a href="https://www.linkedin.com/in/mohammed-mokhtar-26668432b/" target="_blank" class="hero-social-btn linkedin-link" title="LinkedIn">
                        <svg viewBox="0 0 24 24" width="14" height="14" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"><path d="M16 8a6 6 0 0 1 6 6v7h-4v-7a2 2 0 0 0-2-2 2 2 0 0 0-2 2v7h-4v-7a6 6 0 0 1 6-6z"></path><rect x="2" y="9" width="4" height="12"></rect><circle cx="4" cy="4" r="2"></circle></svg>
                        <span>LinkedIn</span>
                    </a>
                </div>
            </div>
            <h1 class="hero-title">Named Entity Recognition (NER)</h1>
            <p class="hero-description">
                A high-performance token classification engine for extracting key entities (People, Organizations, Locations, and Miscellaneous) from unstructured text in real-time.
            </p>
            <div class="hero-badges">
                <div class="badge badge-model">
                    <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 2v20M17 5H9.5a3.5 3.5 0 0 0 0 7h5a3.5 3.5 0 0 1 0 7H6"/></svg>
                    <span>DistilBERT Token Classifier</span>
                </div>
                <div class="badge badge-accuracy">
                    <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><path d="m9 12 2 2 4-4"/></svg>
                    <span>89.70% F1 Accuracy</span>
                </div>
                <div class="badge badge-author">
                    <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M19 21v-2a4 4 0 0 0-4-4H9a4 4 0 0 0-4 4v2"/><circle cx="12" cy="7" r="4"/></svg>
                    <span>Advanced AI Lab</span>
                </div>
            </div>
        </div>
    </div>
    """

def get_sidebar_html():
    """
    Generates the HTML content for the Right Sidebar containing Model Information,
    Dataset information, Architecture specs, and Evaluation metrics.
    """
    return """
    <div class="sidebar-container">
        <div class="sidebar-section">
            <div class="sidebar-title">
                <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="2" width="20" height="8" rx="2" ry="2"/><rect x="2" y="14" width="20" height="8" rx="2" ry="2"/><line x1="6" y1="6" x2="6.01" y2="6"/><line x1="6" y1="18" x2="6.01" y2="18"/></svg>
                <span>Model Information</span>
            </div>
            <div class="sidebar-row">
                <span class="label">Name:</span>
                <span class="value">DistilBERT-NER-CoNLL</span>
            </div>
            <div class="sidebar-row">
                <span class="label">Base Model:</span>
                <span class="value">distilbert-base-uncased</span>
            </div>
            <div class="sidebar-row">
                <span class="label">Parameters:</span>
                <span class="value">66M</span>
            </div>
        </div>

        <div class="sidebar-section">
            <div class="sidebar-title">
                <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/></svg>
                <span>Dataset details</span>
            </div>
            <div class="sidebar-row">
                <span class="label">Name:</span>
                <span class="value">CoNLL-2003</span>
            </div>
            <div class="sidebar-row">
                <span class="label">Type:</span>
                <span class="value">English NER Shared Task</span>
            </div>
            <div class="sidebar-row">
                <span class="label">Source:</span>
                <span class="value">Reuters News Archive</span>
            </div>
        </div>

        <div class="sidebar-section">
            <div class="sidebar-title">
                <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 16V8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73l7 4a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16z"/><polyline points="3.27 6.96 12 12.01 20.73 6.96"/><line x1="12" y1="22.08" x2="12" y2="12"/></svg>
                <span>Architecture</span>
            </div>
            <div class="sidebar-row">
                <span class="label">Type:</span>
                <span class="value">Transformer Encoder</span>
            </div>
            <div class="sidebar-row">
                <span class="label">Layers:</span>
                <span class="value">6 Attention Layers</span>
            </div>
            <div class="sidebar-row">
                <span class="label">Hidden Dim:</span>
                <span class="value">768 dimensions</span>
            </div>
            <div class="sidebar-row">
                <span class="label">Heads:</span>
                <span class="value">12 attention heads</span>
            </div>
        </div>

        <div class="sidebar-section">
            <div class="sidebar-title">
                <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><line x1="18" y1="20" x2="18" y2="10"/><line x1="12" y1="20" x2="12" y2="4"/><line x1="6" y1="20" x2="6" y2="14"/></svg>
                <span>Training Metrics</span>
            </div>
            <div class="sidebar-row">
                <span class="label">F1-Score:</span>
                <span class="value text-success font-semibold">89.70% (93.88% Local)</span>
            </div>
            <div class="sidebar-row">
                <span class="label">Precision:</span>
                <span class="value">93.62%</span>
            </div>
            <div class="sidebar-row">
                <span class="label">Recall:</span>
                <span class="value">94.14%</span>
            </div>
            <div class="sidebar-row">
                <span class="label">Best Epoch:</span>
                <span class="value">3.0 (Step 2634)</span>
            </div>
        </div>
    </div>
    """

def get_footer_html():
    """
    Generates the premium, responsive dashboard footer.
    """
    return """
    <div class="footer-container">
        <div class="footer-left">
            <h4 class="footer-title">Advanced Named Entity Recognition Dashboard</h4>
            <p class="footer-copy">© 2026 Mohammed Mokhtar</p>
        </div>
        <div class="footer-right">
            <a href="https://github.com/mohammedmokhtar77" target="_blank" class="footer-btn">
                <svg class="icon" viewBox="0 0 24 24" width="16" height="16" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"><path d="M9 19c-5 1.5-5-2.5-7-3m14 6v-3.87a3.37 3.37 0 0 0-.94-2.61c3.14-.35 6.44-1.54 6.44-7A5.44 5.44 0 0 0 20 4.77 5.07 5.07 0 0 0 19.91 1S18.73.65 16 2.48a13.38 13.38 0 0 0-7 0C6.27.65 5.09 1 5.09 1A5.07 5.07 0 0 0 5 4.77a5.44 5.44 0 0 0-1.5 3.78c0 5.42 3.3 6.61 6.44 7A3.37 3.37 0 0 0 9 18.13V22"></path></svg>
                <span>GitHub</span>
            </a>
            <a href="https://www.linkedin.com/in/mohammed-mokhtar-26668432b/" target="_blank" class="footer-btn">
                <svg class="icon" viewBox="0 0 24 24" width="16" height="16" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"><path d="M16 8a6 6 0 0 1 6 6v7h-4v-7a2 2 0 0 0-2-2 2 2 0 0 0-2 2v7h-4v-7a6 6 0 0 1 6-6z"></path><rect x="2" y="9" width="4" height="12"></rect><circle cx="4" cy="4" r="2"></circle></svg>
                <span>LinkedIn</span>
            </a>
        </div>
    </div>
    """
