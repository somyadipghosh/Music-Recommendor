# Contributing to AI Music Recommendation System 🎵

First off, thank you for considering contributing to this project! It's people like you that make this project better for everyone.

## 🌟 How Can I Contribute?

### 🐛 Reporting Bugs

Before creating bug reports, please check the existing issues to avoid duplicates. When you create a bug report, include as many details as possible:

**Bug Report Template:**
```markdown
**Describe the bug**
A clear description of what the bug is.

**To Reproduce**
Steps to reproduce the behavior:
1. Go to '...'
2. Click on '....'
3. See error

**Expected behavior**
What you expected to happen.

**Screenshots**
If applicable, add screenshots.

**Environment:**
 - OS: [e.g. Windows 10]
 - Python Version: [e.g. 3.9]
 - Browser: [e.g. Chrome 120]
```

### 💡 Suggesting Enhancements

Enhancement suggestions are tracked as GitHub issues. When creating an enhancement suggestion, include:

- **Use a clear and descriptive title**
- **Provide a detailed description** of the suggested enhancement
- **Explain why this enhancement would be useful**
- **List some examples** of how it would be used

### 🔧 Pull Requests

1. **Fork the repo** and create your branch from `main`
2. **Make your changes** and test thoroughly
3. **Update documentation** if needed
4. **Follow the code style** (PEP 8 for Python)
5. **Write clear commit messages**
6. **Submit a pull request**

## 📝 Development Setup

### Prerequisites
```bash
Python 3.8+
pip or conda
Git
```

### Setup Steps

1. **Clone your fork:**
```bash
git clone https://github.com/your-username/music-recommendation.git
cd music-recommendation
```

2. **Create a virtual environment:**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies:**
```bash
pip install -r requirements.txt
pip install -r requirements-dev.txt  # If you have dev dependencies
```

4. **Create a new branch:**
```bash
git checkout -b feature/your-feature-name
```

5. **Make your changes and test:**
```bash
python train_model.py  # Test model training
streamlit run app.py   # Test the app
```

6. **Commit and push:**
```bash
git add .
git commit -m "Add: your feature description"
git push origin feature/your-feature-name
```

## 🎨 Code Style

### Python Style Guide

- Follow **PEP 8** guidelines
- Use **4 spaces** for indentation
- Maximum line length: **88 characters** (Black formatter)
- Use **type hints** where appropriate
- Write **docstrings** for functions and classes

**Example:**
```python
def get_recommendations(song_idx: int, df: pd.DataFrame, 
                       similarity_matrix: np.ndarray, 
                       top_n: int = 10) -> tuple:
    """
    Get top N similar songs based on similarity scores.
    
    Args:
        song_idx: Index of the selected song
        df: DataFrame containing song data
        similarity_matrix: Precomputed similarity matrix
        top_n: Number of recommendations to return
        
    Returns:
        tuple: (indices of similar songs, similarity scores)
    """
    # Implementation here
    pass
```

### Documentation Style

- Use **Markdown** for documentation
- Include **code examples** where helpful
- Add **screenshots** for UI features
- Keep documentation **up-to-date**

## 🧪 Testing

Before submitting a PR, ensure:

- [ ] The model trains successfully
- [ ] The app runs without errors
- [ ] Search functionality works
- [ ] Recommendations are generated correctly
- [ ] All UI elements display properly
- [ ] No console errors in browser

## 📋 Commit Message Guidelines

Follow this format:
```
Type: Brief description

Detailed description if needed

Examples:
- Add: New search feature
- Fix: Text visibility issue in dark mode
- Update: README with installation steps
- Refactor: Similarity calculation function
- Docs: Add contributing guidelines
```

**Types:**
- `Add`: New feature
- `Fix`: Bug fix
- `Update`: Update existing feature
- `Refactor`: Code refactoring
- `Docs`: Documentation only
- `Style`: Code style changes
- `Test`: Adding tests
- `Chore`: Maintenance tasks

## 🎯 Areas to Contribute

### High Priority
- [ ] Add more recommendation algorithms (collaborative filtering, hybrid)
- [ ] Implement user ratings system
- [ ] Add playlist creation feature
- [ ] Improve performance for large datasets
- [ ] Add unit tests

### Medium Priority
- [ ] Add more visualization options
- [ ] Implement song preview/playback
- [ ] Add export recommendations feature
- [ ] Improve mobile responsiveness
- [ ] Add dark/light theme toggle

### Low Priority
- [ ] Add more filters (tempo, key, etc.)
- [ ] Implement user profiles
- [ ] Add social sharing features
- [ ] Create API endpoints
- [ ] Add multilingual support

## 🤝 Community Guidelines

### Be Respectful
- Be welcoming and inclusive
- Respect differing viewpoints
- Accept constructive criticism
- Focus on what's best for the community

### Be Collaborative
- Help others learn
- Share knowledge generously
- Provide constructive feedback
- Acknowledge contributions

## 📞 Getting Help

- **GitHub Issues**: For bugs and feature requests
- **GitHub Discussions**: For questions and ideas
- **Email**: your.email@example.com

## 🏆 Recognition

Contributors will be:
- Listed in the README
- Acknowledged in release notes
- Given credit in documentation

Thank you for contributing! 🎉

---

**Happy Coding!** 🎵💻
