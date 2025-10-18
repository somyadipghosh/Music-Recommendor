<div align="center">

# 🎵 AI Music Recommendation System 🎧

### *Discover Your Next Favorite Song with the Power of AI*

<img src="https://readme-typing-svg.herokuapp.com?font=Fira+Code&size=32&duration=2800&pause=2000&color=1DB954&center=true&vCenter=true&width=940&lines=Welcome+to+AI+Music+Recommender!;28%2C000%2B+Songs+at+Your+Fingertips;Powered+by+Machine+Learning;Built+with+%E2%9D%A4%EF%B8%8F+and+Python" alt="Typing SVG" />

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.29%2B-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io/)
[![scikit-learn](https://img.shields.io/badge/scikit--learn-1.3%2B-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white)](https://scikit-learn.org/)
[![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](LICENSE)
[![Status](https://img.shields.io/badge/Status-Active-success?style=for-the-badge)](https://github.com)

<img src="https://user-images.githubusercontent.com/74038190/212284100-561aa473-3905-4a80-b561-0d28506553ee.gif" width="700">

</div>

---

## 📋 Table of Contents

- [✨ Features](#-features)
- [🎯 Demo](#-demo)
- [🚀 Quick Start](#-quick-start)
- [💡 How It Works](#-how-it-works)
- [🛠️ Technology Stack](#️-technology-stack)
- [📊 Dataset](#-dataset)
- [🎼 Audio Features](#-audio-features)
- [📸 Screenshots](#-screenshots)
- [🔧 Configuration](#-configuration)
- [📁 Project Structure](#-project-structure)
- [🤝 Contributing](#-contributing)
- [👨‍💻 Author](#-author)
- [📝 License](#-license)
- [🙏 Acknowledgments](#-acknowledgments)

---

<div align="center">

## ✨ Features

</div>

<table>
<tr>
<td width="50%">

### 🎯 Smart Recommendations
- 🤖 **AI-Powered**: Content-based filtering algorithm
- ⚡ **Real-time**: Instant recommendations
- 🎚️ **Adjustable**: 5-20 recommendations per query
- 🎯 **Accurate**: Cosine similarity scoring

</td>
<td width="50%">

### 🎨 Beautiful UI
- 🌈 **Gradient Design**: Modern, colorful interface
- 💫 **Animations**: Smooth transitions & effects
- 📱 **Responsive**: Works on all devices
- 🎭 **Interactive**: Hover effects & visual feedback

</td>
</tr>
<tr>
<td width="50%">

### 🔍 Dual Search System
- ⌨️ **Type to Search**: Real-time filtering
- 📋 **Dropdown Selection**: Browse all songs
- 🔎 **Smart Filter**: Search by song or artist
- 🎪 **Genre & Year Filters**: Narrow down results

</td>
<td width="50%">

### 📊 Rich Visualizations
- 📈 **Interactive Charts**: Plotly-powered graphs
- 🎼 **Feature Comparison**: Radar charts
- 📊 **Genre Distribution**: Pie charts
- 📉 **Timeline Analysis**: Area charts

</td>
</tr>
</table>

---

<div align="center">

## 🎯 Demo

### See It In Action!

<img src="https://user-images.githubusercontent.com/74038190/212284115-f47cd8ff-2ffb-4b04-b5bf-4d1c14c0247f.gif" width="500">

**Live Demo:** `http://localhost:8501` (after running the app)

</div>

---

<div align="center">

## 🚀 Quick Start

<img src="https://user-images.githubusercontent.com/74038190/212257454-16e3712e-945a-4ca2-b238-408ad0bf87e6.gif" width="100">

</div>

### Step 1: Clone the Repository

```bash
git clone https://github.com/yourusername/music-recommendation.git
cd music_recommendation
```

### Step 2: Install Dependencies

```bash
pip install -r requirements.txt
```

<details>
<summary>📦 <b>Dependencies Include:</b></summary>

- `streamlit` - Web application framework
- `pandas` - Data manipulation
- `numpy` - Numerical computing
- `scikit-learn` - Machine learning
- `plotly` - Interactive visualizations

</details>

### Step 3: Train the Model

```bash
python train_model.py
```

<div align="center">
<img src="https://user-images.githubusercontent.com/74038190/212257472-08e52665-c503-4bd9-aa20-f5a4dae769b5.gif" width="100">
</div>

**Expected Output:**
```
============================================================
MUSIC RECOMMENDATION SYSTEM - MODEL TRAINING
============================================================
Loading dataset...
Dataset loaded: 28372 songs
Preparing features...
Calculating similarity matrix...
Saving model artifacts...
TRAINING COMPLETED SUCCESSFULLY!
============================================================
```

### Step 4: Launch the App

```bash
streamlit run app.py
```

or

```bash
python -m streamlit run app.py
```

<div align="center">

**🎉 Your app will open at `http://localhost:8501`**

<img src="https://user-images.githubusercontent.com/74038190/212284158-e840e285-664b-44d7-b79b-e264b5e54825.gif" width="400">

</div>

---

<div align="center">

## 💡 How It Works

<img src="https://user-images.githubusercontent.com/74038190/229223156-0cbdaba9-3128-4d8e-8719-b6b4cf741b67.gif" width="500">

</div>

### 🔬 The Recommendation Pipeline

```mermaid
graph LR
    A[🎵 Select Song] --> B[📊 Extract Features]
    B --> C[🔢 Normalize Data]
    C --> D[🧮 Calculate Similarity]
    D --> E[🎯 Rank Songs]
    E --> F[✨ Return Top Matches]
    F --> G[🎨 Visualize Results]
```

### 📐 Algorithm Details

<table>
<tr>
<th>Step</th>
<th>Process</th>
<th>Technology</th>
</tr>
<tr>
<td>1️⃣ Feature Extraction</td>
<td>Extract 6 audio features from each song</td>
<td>Pandas, NumPy</td>
</tr>
<tr>
<td>2️⃣ Normalization</td>
<td>Standardize features using StandardScaler</td>
<td>scikit-learn</td>
</tr>
<tr>
<td>3️⃣ Similarity Matrix</td>
<td>Calculate cosine similarity (28,372 × 28,372)</td>
<td>scikit-learn</td>
</tr>
<tr>
<td>4️⃣ Recommendation</td>
<td>Sort by similarity score and return top-N</td>
<td>NumPy</td>
</tr>
<tr>
<td>5️⃣ Visualization</td>
<td>Generate interactive charts and cards</td>
<td>Plotly, Streamlit</td>
</tr>
</table>

#### 🧮 Cosine Similarity Formula

The system uses **Cosine Similarity** to measure how similar two songs are:

```
similarity(A, B) = (A · B) / (||A|| × ||B||)
```

Where:
- `A, B` are feature vectors of two songs
- `A · B` is the dot product
- `||A||, ||B||` are the magnitudes

**Score Range:** 0.0 (completely different) to 1.0 (identical)

---

<div align="center">

## 🛠️ Technology Stack

<img src="https://user-images.githubusercontent.com/74038190/212257465-7ce8d493-cac5-494e-982a-5a9deb852c4b.gif" width="100">

</div>

### Core Technologies

<div align="center">

| Technology | Version | Purpose |
|------------|---------|---------|
| ![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white) | 3.8+ | Core Language |
| ![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=flat&logo=streamlit&logoColor=white) | 1.29+ | Web Framework |
| ![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?style=flat&logo=scikit-learn&logoColor=white) | 1.3+ | Machine Learning |
| ![Pandas](https://img.shields.io/badge/Pandas-150458?style=flat&logo=pandas&logoColor=white) | 2.1+ | Data Processing |
| ![NumPy](https://img.shields.io/badge/NumPy-013243?style=flat&logo=numpy&logoColor=white) | 1.26+ | Numerical Computing |
| ![Plotly](https://img.shields.io/badge/Plotly-3F4F75?style=flat&logo=plotly&logoColor=white) | 5.18+ | Visualizations |

</div>

### Architecture

```
┌─────────────────────────────────────────────────────────┐
│                    Frontend (Streamlit)                  │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌─────────┐ │
│  │  Search  │  │  Filter  │  │  Results │  │  Charts │ │
│  └──────────┘  └──────────┘  └──────────┘  └─────────┘ │
└─────────────────────────────────────────────────────────┘
                          │
                          ▼
┌─────────────────────────────────────────────────────────┐
│            Machine Learning Engine (scikit-learn)        │
│  ┌──────────────────┐      ┌───────────────────────┐   │
│  │ Feature Scaling  │ ───▶ │ Cosine Similarity     │   │
│  │ (StandardScaler) │      │ (28,372 × 28,372)     │   │
│  └──────────────────┘      └───────────────────────┘   │
└─────────────────────────────────────────────────────────┘
                          │
                          ▼
┌─────────────────────────────────────────────────────────┐
│              Data Layer (Pandas/NumPy)                   │
│  ┌──────────────────┐      ┌───────────────────────┐   │
│  │  Dataset         │ ───▶ │  Similarity Matrix    │   │
│  │  (28,372 songs)  │      │  (Cached in memory)   │   │
│  └──────────────────┘      └───────────────────────┘   │
└─────────────────────────────────────────────────────────┘
```

---

<div align="center">

## 📊 Dataset

<img src="https://user-images.githubusercontent.com/74038190/212257467-871d32b7-e401-42e8-a166-fcfd7baa4c6b.gif" width="100">

</div>

### 📈 Dataset Statistics

<div align="center">

| Metric | Count |
|--------|-------|
| 🎵 **Total Songs** | 28,372 |
| 🎸 **Unique Genres** | 7 |
| 🎤 **Unique Artists** | 5,426 |
| 📅 **Year Range** | 1950 - 2019 |
| 🏷️ **Features per Song** | 30+ |

</div>

### 🎼 Genre Distribution

```
Pop        ████████████████████████░░░░░░  7,042 songs  (24.8%)
Country    ███████████████████░░░░░░░░░░░  5,445 songs  (19.2%)
Blues      ████████████████░░░░░░░░░░░░░░  4,604 songs  (16.2%)
Rock       ██████████████░░░░░░░░░░░░░░░░  4,034 songs  (14.2%)
Jazz       █████████████░░░░░░░░░░░░░░░░░  3,845 songs  (13.5%)
Hip-Hop    ████████░░░░░░░░░░░░░░░░░░░░░░  2,402 songs   (8.5%)
Other      ███░░░░░░░░░░░░░░░░░░░░░░░░░░░  1,000 songs   (3.5%)
```

### 📅 Timeline Coverage

```
1950s  ████████░░░░░░░░░░░░░░░░  2,840 songs
1960s  ████████████░░░░░░░░░░░░  4,256 songs
1970s  ██████████████░░░░░░░░░░  5,127 songs
1980s  ████████████████░░░░░░░░  5,891 songs
1990s  ████████████████████░░░░  6,234 songs
2000s  ██████████████████████░░  6,892 songs
2010s  ████████████████████████  7,132 songs
```

---

<div align="center">

## 🎼 Audio Features

<img src="https://user-images.githubusercontent.com/74038190/212257460-738ff738-247f-4445-a718-cdd0ca76e2db.gif" width="100">

</div>

### 🎚️ Feature Descriptions

<details open>
<summary><b>🕺 Danceability</b> (0.0 - 1.0)</summary>

How suitable a track is for dancing based on tempo, rhythm stability, beat strength, and overall regularity.

- **0.0 - 0.3**: Not suitable for dancing
- **0.3 - 0.6**: Moderately danceable  
- **0.6 - 1.0**: Highly danceable

</details>

<details open>
<summary><b>⚡ Energy</b> (0.0 - 1.0)</summary>

Perceptual measure of intensity and activity. Energetic tracks feel fast, loud, and noisy.

- **0.0 - 0.3**: Calm, quiet (e.g., classical, ambient)
- **0.3 - 0.6**: Moderate intensity
- **0.6 - 1.0**: High energy (e.g., metal, EDM)

</details>

<details open>
<summary><b>😊 Valence</b> (0.0 - 1.0)</summary>

Musical positiveness conveyed by a track. High valence = happy/cheerful, low valence = sad/angry.

- **0.0 - 0.3**: Sad, depressed, angry
- **0.3 - 0.7**: Neutral mood
- **0.7 - 1.0**: Happy, cheerful, euphoric

</details>

<details open>
<summary><b>🎸 Acousticness</b> (0.0 - 1.0)</summary>

Confidence measure of whether the track is acoustic.

- **0.0 - 0.3**: Electronic/heavily produced
- **0.3 - 0.6**: Mixed acoustic/electric
- **0.6 - 1.0**: Acoustic instruments dominant

</details>

<details open>
<summary><b>🎼 Instrumentalness</b> (0.0 - 1.0)</summary>

Predicts whether a track contains no vocals.

- **0.0 - 0.3**: Vocal-heavy tracks
- **0.3 - 0.7**: Mixed vocals/instrumental
- **0.7 - 1.0**: No vocals (instrumental)

</details>

<details open>
<summary><b>🔊 Loudness</b> (dB)</summary>

Overall loudness of a track in decibels (dB).

- **-60 to -30 dB**: Quiet, soft music
- **-30 to -10 dB**: Moderate volume
- **-10 to 0 dB**: Loud, high-energy tracks

</details>

---

<div align="center">

## 📸 Screenshots

<img src="https://user-images.githubusercontent.com/74038190/212257468-1e9a91f1-b626-4baa-b15d-5c385dfa7ed2.gif" width="100">

</div>

### 🎯 Main Interface

<div align="center">

**Type to Search Feature**
> Real-time search with instant results

**Recommendation Results**
> Beautiful cards with similarity scores

**Data Exploration**
> Interactive charts and statistics

</div>

### 🎨 UI Highlights

- ✨ Gradient backgrounds
- 🎭 Hover animations
- 📊 Interactive charts
- 🎯 Color-coded rankings
- 💫 Smooth transitions

---

<div align="center">

## 🔧 Configuration

<img src="https://user-images.githubusercontent.com/74038190/212257465-7ce8d493-cac5-494e-982a-5a9deb852c4b.gif" width="100">

</div>

### ⚙️ Customization Options

#### 1. Number of Recommendations

Adjust in sidebar (5-20 recommendations):
```python
top_n = st.sidebar.slider("Number of Recommendations", 5, 20, 10)
```

#### 2. Audio Features Used

Edit in `train_model.py`:
```python
audio_features = [
    'danceability', 'loudness', 'acousticness', 
    'instrumentalness', 'valence', 'energy'
]
```

#### 3. Similarity Metric

Modify similarity calculation in `train_model.py`:
```python
from sklearn.metrics.pairwise import cosine_similarity
# Can be changed to: euclidean_distances, manhattan_distances, etc.
```

#### 4. UI Theme

Customize colors in `app.py` CSS:
```python
# Primary color
primary_color = "#1DB954"  # Spotify green

# Gradient schemes
gradient_1 = "linear-gradient(135deg, #667eea 0%, #764ba2 100%)"
gradient_2 = "linear-gradient(135deg, #f093fb 0%, #f5576c 100%)"
```

---

<div align="center">

## 📁 Project Structure

</div>

```
music_recommendation/
│
├── 📂 dataset/
│   └── 📄 tcc_ceds_music.csv          # 28K+ songs dataset
│
├── 📂 model/                           # Generated after training
│   ├── 📄 processed_data.csv          # Cleaned dataset
│   ├── 📄 similarity_matrix.npy       # 28K×28K similarity matrix
│   ├── 📄 scaler.pkl                  # Feature scaler
│   └── 📄 features.pkl                # Feature list
│
├── 📄 train_model.py                   # 🤖 ML training script
├── 📄 app.py                           # 🎨 Streamlit web app
├── 📄 requirements.txt                 # 📦 Dependencies
│
├── 📄 README.md                        # 📖 This file
├── 📄 QUICK_START.md                   # 🚀 Quick start guide
├── 📄 EXAMPLES.md                      # 💡 Usage examples
├── 📄 SEARCH_GUIDE.md                  # 🔍 Search feature guide
├── 📄 UI_IMPROVEMENTS.md               # 🎨 UI documentation
└── 📄 VISIBILITY_FIXES.md              # 🔧 Bug fixes log
```

---

<div align="center">

## 🤝 Contributing

<img src="https://user-images.githubusercontent.com/74038190/212257454-16e3712e-945a-4ca2-b238-408ad0bf87e6.gif" width="100">

</div>

Contributions are always welcome! Here's how you can help:

### 🐛 Report Bugs
Found a bug? [Open an issue](https://github.com/somyadipghosh/music-recommendation/issues)

### 💡 Suggest Features
Have ideas? [Start a discussion](https://github.com/somyadipghosh/music-recommendation/discussions)

### 🔧 Submit Pull Requests

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

### 📝 Improve Documentation
Help make this README even better!

---

<div align="center">

## 👨‍💻 Author

<img src="https://user-images.githubusercontent.com/74038190/212257472-08e52665-c503-4bd9-aa20-f5a4dae769b5.gif" width="100">

### **Somyadip Ghosh**

*Passionate about AI, Machine Learning, and Music* 🎵

</div>

<div align="center">

[![GitHub](https://img.shields.io/badge/GitHub-100000?style=for-the-badge&logo=github&logoColor=white)](https://github.com/yourusername)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)](https://linkedin.com/in/yourusername)
[![Twitter](https://img.shields.io/badge/Twitter-1DA1F2?style=for-the-badge&logo=twitter&logoColor=white)](https://twitter.com/yourusername)
[![Portfolio](https://img.shields.io/badge/Portfolio-255E63?style=for-the-badge&logo=About.me&logoColor=white)](https://yourportfolio.com)
[![Email](https://img.shields.io/badge/Email-D14836?style=for-the-badge&logo=gmail&logoColor=white)](mailto:your.email@example.com)

</div>

### 🎯 About Me

```python
class Developer:
    def __init__(self):
        self.name = "Your Name"
        self.role = "Data Scientist | ML Engineer"
        self.location = "Your City, Country"
        self.education = "Your University/Degree"
        
    def say_hi(self):
        print("Thanks for checking out my project!")
        
    def current_work(self):
        return {
            "focus": "Machine Learning & AI",
            "learning": ["Deep Learning", "NLP", "Computer Vision"],
            "interests": ["Music Tech", "Recommendation Systems", "Data Science"]
        }

me = Developer()
me.say_hi()
```

### 💼 Skills & Expertise

<div align="center">

![Python](https://img.shields.io/badge/Python-Expert-3776AB?style=flat&logo=python&logoColor=white)
![Machine Learning](https://img.shields.io/badge/Machine_Learning-Advanced-FF6F00?style=flat&logo=tensorflow&logoColor=white)
![Data Science](https://img.shields.io/badge/Data_Science-Advanced-4285F4?style=flat&logo=google-analytics&logoColor=white)
![Web Development](https://img.shields.io/badge/Web_Dev-Intermediate-E34F26?style=flat&logo=html5&logoColor=white)

</div>

### 🏆 Achievements

- 🎓 **Degree**: Computer Science / Data Science
- 💼 **Experience**: X years in ML/AI
- 🏅 **Certifications**: Machine Learning, Deep Learning
- 📚 **Publications**: Research papers / blog posts
- 🌟 **Open Source**: Active contributor

### 📫 Get In Touch

I'm always open to interesting conversations and collaboration opportunities!

- 💬 Ask me about **Python, ML, Data Science**
- 🔭 Currently working on **AI/ML projects**
- 🌱 Learning **Advanced Deep Learning techniques**
- ⚡ Fun fact: **Music + AI = ❤️**

---

<div align="center">

## 📝 License

<img src="https://user-images.githubusercontent.com/74038190/212257465-7ce8d493-cac5-494e-982a-5a9deb852c4b.gif" width="100">

This project is licensed under the **MIT License** - see the [LICENSE](LICENSE) file for details.

```
MIT License

Copyright (c) 2025 Your Name

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

</div>

---

<div align="center">

## 🙏 Acknowledgments

<img src="https://user-images.githubusercontent.com/74038190/212284158-e840e285-664b-44d7-b79b-e264b5e54825.gif" width="400">

</div>

### 🎵 Special Thanks To:

- **[TCC CEDS Music Dataset](https://www.kaggle.com/)** - For providing the comprehensive music dataset
- **[Streamlit](https://streamlit.io/)** - For the amazing web framework
- **[scikit-learn](https://scikit-learn.org/)** - For powerful ML algorithms
- **[Plotly](https://plotly.com/)** - For beautiful visualizations
- **[Pandas](https://pandas.pydata.org/)** - For data manipulation tools
- **[NumPy](https://numpy.org/)** - For numerical computing capabilities

### 🌟 Inspiration

This project was inspired by:
- Spotify's recommendation algorithm
- Content-based filtering research papers
- The passion for discovering new music
- The intersection of AI and music technology

### 📚 Resources & References

- [Content-Based Filtering](https://en.wikipedia.org/wiki/Recommender_system#Content-based_filtering)
- [Cosine Similarity Explained](https://www.machinelearningplus.com/nlp/cosine-similarity/)
- [Music Information Retrieval](https://musicinformationretrieval.com/)
- [Streamlit Documentation](https://docs.streamlit.io/)

---

<div align="center">

## 🌟 Star History

[![Star History Chart](https://api.star-history.com/svg?repos=somyadipghosh/music-recommendation&type=Date)](https://star-history.com/#yourusername/music-recommendation&Date)

</div>

---

<div align="center">

## 📊 Project Statistics

![GitHub repo size](https://img.shields.io/github/repo-size/somyadipghosh/music-recommendation?style=for-the-badge)
![GitHub code size](https://img.shields.io/github/languages/code-size/somyadipghosh/music-recommendation?style=for-the-badge)
![GitHub last commit](https://img.shields.io/github/last-commit/somyadipghosh/music-recommendation?style=for-the-badge)
![GitHub issues](https://img.shields.io/github/issues/somyadipghosh/music-recommendation?style=for-the-badge)
![GitHub pull requests](https://img.shields.io/github/issues-pr/somyadipghosh/music-recommendation?style=for-the-badge)

</div>

---

<div align="center">

## 🎉 Thank You!

<img src="https://user-images.githubusercontent.com/74038190/216644497-1951db19-8f3d-4e44-ac08-8e9d7e0d94a7.gif" width="200">

### If you found this project helpful, please consider:

⭐ **Starring** the repository

🔄 **Sharing** with others

🐛 **Reporting** issues

💡 **Contributing** improvements

### Made with ❤️ and lots of ☕

<img src="https://readme-typing-svg.herokuapp.com?font=Fira+Code&pause=1000&color=1DB954&center=true&vCenter=true&width=435&lines=Happy+Music+Discovery!;Thanks+for+visiting!;Star+%E2%AD%90+if+you+like+it!" alt="Typing SVG" />

</div>

---

<div align="center">

**[⬆ Back to Top](#-ai-music-recommendation-system-)**

<img src="https://capsule-render.vercel.app/api?type=waving&color=gradient&customColorList=6,11,20&height=100&section=footer&fontSize=20" width="100%">

</div>

