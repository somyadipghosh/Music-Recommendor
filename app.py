import streamlit as st
import pandas as pd
import numpy as np
import pickle
import plotly.express as px
import plotly.graph_objects as go
from sklearn.preprocessing import StandardScaler

# Page configuration
st.set_page_config(
    page_title="Music Recommender System",
    page_icon="🎵",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
    /* Main Header Styling */
    .main-header {
        font-size: 3.5rem;
        background: linear-gradient(120deg, #1DB954, #1ed760, #00d4aa);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        font-weight: bold;
        margin-bottom: 1rem;
        animation: fadeIn 1s ease-in;
    }
    
    .subtitle {
        text-align: center;
        color: #888;
        font-size: 1.2rem;
        margin-bottom: 2rem;
    }
    
    /* Song Card Styling */
    .song-card {
        padding: 1.5rem;
        border-radius: 15px;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        margin: 1rem 0;
        box-shadow: 0 8px 16px rgba(0,0,0,0.1);
        transition: transform 0.3s ease, box-shadow 0.3s ease;
        color: white;
    }
    
    .song-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 12px 24px rgba(0,0,0,0.2);
    }
    
    /* Metric Cards */
    .metric-card {
        background: linear-gradient(135deg, #1DB954 0%, #1ed760 100%);
        color: white;
        padding: 1.5rem;
        border-radius: 15px;
        text-align: center;
        box-shadow: 0 4px 8px rgba(0,0,0,0.1);
    }
    
    /* Search Box Enhancement */
    .search-container {
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
        padding: 2rem;
        border-radius: 20px;
        box-shadow: 0 8px 16px rgba(0,0,0,0.1);
        margin-bottom: 2rem;
    }
    
    /* Fix text visibility in inputs */
    .stTextInput > div > div > input {
        color: #000000 !important;
        background-color: #ffffff !important;
    }
    
    .stSelectbox > div > div > select {
        color: #000000 !important;
        background-color: #ffffff !important;
    }
    
    .stSelectbox label {
        color: #000000 !important;
        font-weight: 600 !important;
    }
    
    .stTextInput label {
        color: #000000 !important;
        font-weight: 600 !important;
    }
    
    /* Radio button labels */
    .stRadio label {
        color: #000000 !important;
        font-weight: 600 !important;
    }
    
    .stRadio > div {
        color: #000000 !important;
    }
    
    /* Ensure all text in search container is visible */
    .search-container * {
        color: #000000 !important;
    }
    
    /* Fix metric text */
    [data-testid="stMetricValue"] {
        color: #000000 !important;
    }
    
    [data-testid="stMetricLabel"] {
        color: #000000 !important;
    }
    
    /* Recommendation Card */
    .rec-card {
        background: linear-gradient(135deg, #ffecd2 0%, #fcb69f 100%);
        padding: 1.5rem;
        border-radius: 15px;
        margin: 1rem 0;
        box-shadow: 0 4px 12px rgba(0,0,0,0.1);
        transition: transform 0.2s ease;
    }
    
    .rec-card:hover {
        transform: scale(1.02);
    }
    
    /* Selected Song Card */
    .selected-card {
        background: linear-gradient(135deg, #a8edea 0%, #fed6e3 100%);
        padding: 2rem;
        border-radius: 20px;
        box-shadow: 0 8px 20px rgba(0,0,0,0.15);
        margin: 1.5rem 0;
    }
    
    /* Tab Styling */
    .stTabs [data-baseweb="tab-list"] {
        gap: 2rem;
        background-color: #f0f2f6;
        border-radius: 15px;
        padding: 0.5rem;
    }
    
    .stTabs [data-baseweb="tab"] {
        border-radius: 10px;
        padding: 0.5rem 1rem;
        font-weight: bold;
    }
    
    /* Animation */
    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(-20px); }
        to { opacity: 1; transform: translateY(0); }
    }
    
    @keyframes slideIn {
        from { opacity: 0; transform: translateX(-20px); }
        to { opacity: 1; transform: translateX(0); }
    }
    
    /* Sidebar Styling */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #1DB954 0%, #191414 100%);
    }
    
    [data-testid="stSidebar"] * {
        color: white !important;
    }
    
    [data-testid="stSidebar"] .stMarkdown {
        color: white !important;
    }
    
    [data-testid="stSidebar"] h1, 
    [data-testid="stSidebar"] h2, 
    [data-testid="stSidebar"] h3 {
        color: white !important;
    }
    
    /* Buttons */
    .stButton > button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%) !important;
        color: white !important;
        border: none !important;
        border-radius: 10px !important;
        padding: 0.75rem 2rem !important;
        font-weight: bold !important;
        transition: all 0.3s ease !important;
        box-shadow: 0 4px 8px rgba(0,0,0,0.2) !important;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 6px 12px rgba(0,0,0,0.3) !important;
    }
    
    .stButton > button p {
        color: white !important;
    }
    
    /* Emoji Animations */
    .emoji-float {
        display: inline-block;
        animation: float 3s ease-in-out infinite;
    }
    
    @keyframes float {
        0%, 100% { transform: translateY(0px); }
        50% { transform: translateY(-10px); }
    }
    
    /* Ensure good contrast for all text elements */
    .stMarkdown p, .stMarkdown li, .stMarkdown span {
        color: #e0e0e0 !important;
    }
    
    h1, h2, h3, h4, h5, h6 {
        color: #ffffff !important;
    }
    
    /* Tab text visibility */
    .stTabs [data-baseweb="tab"] {
        color: #000000 !important;
    }
    
    .stTabs [data-baseweb="tab"][aria-selected="true"] {
        color: #1DB954 !important;
        font-weight: bold !important;
    }
    
    /* Expander styling */
    .streamlit-expanderHeader {
        color: #ffffff !important;
        font-weight: 600 !important;
    }
    
    /* Success/Warning/Info messages */
    .stSuccess, .stWarning, .stInfo, .stError {
        color: #000000 !important;
    }
    
    .stSuccess *, .stWarning *, .stInfo *, .stError * {
        color: #000000 !important;
    }
    
    /* DataFrames */
    .dataframe {
        color: #000000 !important;
    }
    
    /* Slider labels */
    .stSlider label {
        color: #ffffff !important;
    }
    
    /* Checkbox labels */
    .stCheckbox label {
        color: #ffffff !important;
    }
    </style>
""", unsafe_allow_html=True)

@st.cache_data
def load_data():
    """Load preprocessed data and model artifacts"""
    try:
        df = pd.read_csv('model/processed_data.csv')
        similarity_matrix = np.load('model/similarity_matrix.npy')
        
        with open('model/scaler.pkl', 'rb') as f:
            scaler = pickle.load(f)
        
        with open('model/features.pkl', 'rb') as f:
            features = pickle.load(f)
        
        return df, similarity_matrix, scaler, features
    except FileNotFoundError:
        st.error("⚠️ Model files not found! Please run train_model.py first.")
        st.stop()

def get_recommendations(song_idx, df, similarity_matrix, top_n=10):
    """Get top N similar songs"""
    # Get similarity scores for the selected song
    similarity_scores = list(enumerate(similarity_matrix[song_idx]))
    
    # Sort by similarity score (descending)
    similarity_scores = sorted(similarity_scores, key=lambda x: x[1], reverse=True)
    
    # Get top N similar songs (excluding the song itself)
    similar_songs = similarity_scores[1:top_n+1]
    
    # Get indices and scores
    indices = [i[0] for i in similar_songs]
    scores = [i[1] for i in similar_songs]
    
    return indices, scores

def display_song_card(row, similarity_score=None, is_selected=False):
    """Display a song card with enhanced styling"""
    card_class = "selected-card" if is_selected else "rec-card"
    
    with st.container():
        if is_selected:
            st.markdown(f'<div style="background: linear-gradient(135deg, #a8edea 0%, #fed6e3 100%); padding: 2rem; border-radius: 20px; box-shadow: 0 8px 20px rgba(0,0,0,0.15); margin: 1.5rem 0;">', unsafe_allow_html=True)
        else:
            st.markdown(f'<div style="background: linear-gradient(135deg, #ffecd2 0%, #fcb69f 100%); padding: 1.5rem; border-radius: 15px; margin: 1rem 0; box-shadow: 0 4px 12px rgba(0,0,0,0.1);">', unsafe_allow_html=True)
        
        col1, col2 = st.columns([3, 1])
        
        with col1:
            icon = "🎯" if is_selected else "🎵"
            st.markdown(f"### {icon} **{row['track_name']}**")
            st.markdown(f"🎤 **Artist:** {row['artist_name']}")
            st.markdown(f"🎸 **Genre:** {row['genre'].title()} | 📅 **Year:** {int(row['release_date']) if pd.notna(row['release_date']) else 'Unknown'}")
        
        with col2:
            if similarity_score:
                percentage = similarity_score * 100
                color = "#00d4aa" if percentage > 80 else "#1DB954" if percentage > 60 else "#ffa500"
                st.markdown(f'<div style="background-color: {color}; color: white; padding: 1rem; border-radius: 10px; text-align: center;"><h3 style="margin:0;">{percentage:.1f}%</h3><p style="margin:0; font-size: 0.8rem;">Match</p></div>', unsafe_allow_html=True)
        
        st.markdown("")
        
        # Audio features with enhanced visualization
        col1, col2, col3, col4, col5, col6 = st.columns(6)
        
        with col1:
            st.metric("🕺 Dance", f"{row['danceability']:.2f}", delta=None)
        with col2:
            st.metric("⚡ Energy", f"{row['energy']:.2f}", delta=None)
        with col3:
            st.metric("😊 Valence", f"{row['valence']:.2f}", delta=None)
        with col4:
            st.metric("🎸 Acoustic", f"{row['acousticness']:.2f}", delta=None)
        with col5:
            st.metric("🎼 Instrument", f"{row['instrumentalness']:.2f}", delta=None)
        with col6:
            st.metric("🔊 Loudness", f"{row['loudness']:.2f}", delta=None)
        
        st.markdown("</div>", unsafe_allow_html=True)
        st.markdown("")

def plot_audio_features_comparison(selected_song, recommended_songs, df, features):
    """Create radar chart comparing audio features"""
    # Get audio features for selected song
    selected_features = selected_song[features].values
    
    # Calculate average features for recommended songs
    avg_features = recommended_songs[features].mean().values
    
    fig = go.Figure()
    
    # Add selected song
    fig.add_trace(go.Scatterpolar(
        r=selected_features,
        theta=features,
        fill='toself',
        name='Selected Song',
        line_color='#1DB954'
    ))
    
    # Add recommended songs average
    fig.add_trace(go.Scatterpolar(
        r=avg_features,
        theta=features,
        fill='toself',
        name='Recommended (Avg)',
        line_color='#FF6B6B'
    ))
    
    fig.update_layout(
        polar=dict(
            radialaxis=dict(
                visible=True,
                range=[0, 1]
            )
        ),
        showlegend=True,
        title="Audio Features Comparison",
        height=500
    )
    
    return fig

def plot_genre_distribution(recommended_songs):
    """Plot genre distribution of recommended songs"""
    genre_counts = recommended_songs['genre'].value_counts()
    
    fig = px.pie(
        values=genre_counts.values,
        names=genre_counts.index,
        title="Genre Distribution in Recommendations",
        color_discrete_sequence=px.colors.qualitative.Set3
    )
    
    fig.update_traces(textposition='inside', textinfo='percent+label')
    
    return fig

def main():
    # Header with animation
    st.markdown('<h1 class="main-header"><span class="emoji-float">🎵</span> AI Music Recommender System <span class="emoji-float">🎧</span></h1>', unsafe_allow_html=True)
    st.markdown('<p class="subtitle">✨ Discover your next favorite song powered by AI ✨</p>', unsafe_allow_html=True)
    
    # Load data
    with st.spinner('🎵 Loading model and data...'):
        df, similarity_matrix, scaler, features = load_data()
    
    # Sidebar
    st.sidebar.header("🎛️ Settings")
    
    # Dataset statistics
    st.sidebar.markdown("### 📊 Dataset Statistics")
    st.sidebar.metric("Total Songs", len(df))
    st.sidebar.metric("Genres", df['genre'].nunique())
    st.sidebar.metric("Artists", df['artist_name'].nunique())
    
    # Number of recommendations
    top_n = st.sidebar.slider("Number of Recommendations", 5, 20, 10)
    
    # Filter options
    st.sidebar.markdown("### 🔍 Filters")
    filter_by_genre = st.sidebar.checkbox("Filter by Genre")
    selected_genre = None
    if filter_by_genre:
        genres = sorted(df['genre'].unique())
        selected_genre = st.sidebar.selectbox("Select Genre", genres)
    
    filter_by_year = st.sidebar.checkbox("Filter by Year Range")
    year_range = None
    if filter_by_year:
        min_year = int(df['release_date'].min())
        max_year = int(df['release_date'].max())
        year_range = st.sidebar.slider("Year Range", min_year, max_year, (min_year, max_year))
    
    # Main content
    tab1, tab2, tab3 = st.tabs(["🎵 Get Recommendations", "📊 Explore Dataset", "ℹ️ About"])
    
    with tab1:
        st.markdown("## 🎯 Find Your Perfect Match")
        st.markdown("")
        
        # Apply filters
        filtered_df = df.copy()
        if filter_by_genre and selected_genre:
            filtered_df = filtered_df[filtered_df['genre'] == selected_genre]
        if filter_by_year and year_range:
            filtered_df = filtered_df[
                (filtered_df['release_date'] >= year_range[0]) & 
                (filtered_df['release_date'] <= year_range[1])
            ]
        
        # Enhanced search container
        st.markdown('<div class="search-container">', unsafe_allow_html=True)
        
        # Search method selection with clear visibility
        st.markdown('<h3 style="color: #000000; margin-bottom: 1rem;">🔍 How would you like to search?</h3>', unsafe_allow_html=True)
        search_method = st.radio(
            "Search Method",
            ["Type to Search", "Select from Dropdown"],
            horizontal=True,
            help="Choose your preferred search method",
            label_visibility="collapsed"
        )
        
        st.markdown("")
        
        selected_song_str = None
        
        if search_method == "Type to Search":
            col1, col2 = st.columns([3, 1])
            
            with col1:
                # Text input with autocomplete-like functionality
                st.markdown('<p style="color: #000000; font-weight: 600; margin-bottom: 0.5rem;">🎵 Enter song name or artist:</p>', unsafe_allow_html=True)
                search_query = st.text_input(
                    "Search Input",
                    placeholder="e.g., 'Blue Velvet' or 'Bobby Vinton'",
                    help="Type any part of the song name or artist name",
                    label_visibility="collapsed"
                )
                
                if search_query:
                    # Filter songs based on search query
                    mask = (
                        filtered_df['track_name'].str.contains(search_query, case=False, na=False) |
                        filtered_df['artist_name'].str.contains(search_query, case=False, na=False)
                    )
                    search_results = filtered_df[mask]
                    
                    if len(search_results) > 0:
                        st.markdown(f'<div style="background-color: #d4edda; color: #155724; padding: 1rem; border-radius: 10px; margin: 1rem 0;"><strong>✅ Found {len(search_results)} matching songs!</strong></div>', unsafe_allow_html=True)
                        
                        # Display search results as a selectbox
                        song_list = [f"{row['track_name']} - {row['artist_name']}" 
                                    for idx, row in search_results.iterrows()]
                        st.markdown('<p style="color: #000000; font-weight: 600; margin-bottom: 0.5rem;">Select from results:</p>', unsafe_allow_html=True)
                        selected_song_str = st.selectbox(
                            "Select from results:",
                            song_list,
                            key="search_results",
                            label_visibility="collapsed"
                        )
                    else:
                        st.markdown(f'<div style="background-color: #fff3cd; color: #856404; padding: 1rem; border-radius: 10px; margin: 1rem 0;"><strong>⚠️ No songs found. Try a different search term.</strong></div>', unsafe_allow_html=True)
            
            with col2:
                st.write("")
                st.write("")
                result_count = len(search_results) if search_query and 'search_results' in locals() else 0
                st.markdown(f'<div style="background: linear-gradient(135deg, #1DB954 0%, #1ed760 100%); color: white; padding: 1.5rem; border-radius: 15px; text-align: center; box-shadow: 0 4px 8px rgba(0,0,0,0.1);"><h3 style="color: white; margin: 0;">{result_count}</h3><p style="color: white; margin: 0; font-size: 0.9rem;">🎵 Results</p></div>', unsafe_allow_html=True)
        
        else:  # Select from Dropdown
            col1, col2 = st.columns([3, 1])
            
            with col1:
                # Create searchable list
                st.markdown('<p style="color: #000000; font-weight: 600; margin-bottom: 0.5rem;">🎵 Choose a song:</p>', unsafe_allow_html=True)
                song_list = [f"{row['track_name']} - {row['artist_name']}" 
                            for idx, row in filtered_df.iterrows()]
                selected_song_str = st.selectbox(
                    "Song Selection",
                    song_list,
                    help="Scroll or type to filter",
                    label_visibility="collapsed"
                )
            
            with col2:
                st.write("")
                st.write("")
                st.markdown(f'<div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 1.5rem; border-radius: 15px; text-align: center; box-shadow: 0 4px 8px rgba(0,0,0,0.1);"><h3 style="color: white; margin: 0;">{len(filtered_df):,}</h3><p style="color: white; margin: 0; font-size: 0.9rem;">📚 Total Songs</p></div>', unsafe_allow_html=True)
        
        st.markdown("")
        
        # Get recommendations button with enhanced styling
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            search_button = st.button(
                "🎯 Get Recommendations",
                type="primary",
                use_container_width=True,
                help="Click to find similar songs!"
            )
        
        st.markdown('</div>', unsafe_allow_html=True)
        
        if search_button and selected_song_str:
            # Find the song index
            song_idx = filtered_df[
                filtered_df.apply(
                    lambda x: f"{x['track_name']} - {x['artist_name']}" == selected_song_str, 
                    axis=1
                )
            ].index[0]
            
            # Get the actual position in the original dataframe
            actual_idx = df.index.get_loc(song_idx)
            
            # Display selected song with animation
            st.markdown("---")
            st.markdown("## 🎯 Your Selected Song")
            st.markdown("")
            
            selected_song = df.iloc[actual_idx]
            display_song_card(selected_song, is_selected=True)
            
            # Get recommendations with progress
            progress_bar = st.progress(0)
            status_text = st.empty()
            
            status_text.text("🔍 Analyzing audio features...")
            progress_bar.progress(25)
            
            rec_indices, scores = get_recommendations(actual_idx, df, similarity_matrix, top_n)
            recommended_songs = df.iloc[rec_indices]
            
            status_text.text("🎵 Finding similar songs...")
            progress_bar.progress(75)
            
            status_text.text("✨ Preparing recommendations...")
            progress_bar.progress(100)
            
            # Clear progress indicators
            import time
            time.sleep(0.5)
            progress_bar.empty()
            status_text.empty()
            
            # Display recommendations with enhanced styling
            st.markdown("---")
            st.markdown(f"## 🎼 Top {top_n} Recommendations for You")
            st.markdown("*Based on audio feature similarity*")
            st.markdown("")
            
            # Create tabs for different view modes
            view_tabs = st.tabs(["🎵 Card View", "📊 Table View"])
            
            with view_tabs[0]:
                for i, (idx, score) in enumerate(zip(rec_indices, scores), 1):
                    # Color-coded ranking badges
                    if i <= 3:
                        badge_color = "#FFD700"  # Gold
                        emoji = "🥇" if i == 1 else "🥈" if i == 2 else "🥉"
                    else:
                        badge_color = "#1DB954"
                        emoji = "🎵"
                    
                    st.markdown(f'<div style="background-color: {badge_color}; color: white; padding: 0.5rem 1rem; border-radius: 10px; display: inline-block; margin-bottom: 0.5rem; font-weight: bold;">{emoji} Rank #{i}</div>', unsafe_allow_html=True)
                    display_song_card(df.iloc[idx], score)
            
            with view_tabs[1]:
                # Create a formatted dataframe
                display_df = recommended_songs[['track_name', 'artist_name', 'genre', 'release_date', 
                                               'danceability', 'energy', 'valence', 'acousticness']].copy()
                display_df['similarity_score'] = [f"{s*100:.1f}%" for s in scores]
                display_df['rank'] = range(1, len(display_df) + 1)
                display_df = display_df[['rank', 'track_name', 'artist_name', 'genre', 'release_date', 
                                        'similarity_score', 'danceability', 'energy', 'valence', 'acousticness']]
                display_df.columns = ['#', 'Song', 'Artist', 'Genre', 'Year', 'Match %', 
                                     'Dance', 'Energy', 'Valence', 'Acoustic']
                
                st.dataframe(
                    display_df,
                    use_container_width=True,
                    hide_index=True,
                    column_config={
                        "#": st.column_config.NumberColumn("Rank", help="Recommendation rank"),
                        "Match %": st.column_config.TextColumn("Match %", help="Similarity percentage"),
                    }
                )
            
            # Visualizations
            st.markdown("## 📊 Analysis")
            
            col1, col2 = st.columns(2)
            
            with col1:
                # Audio features comparison
                fig1 = plot_audio_features_comparison(selected_song, recommended_songs, df, features)
                st.plotly_chart(fig1, use_container_width=True)
            
            with col2:
                # Genre distribution
                fig2 = plot_genre_distribution(recommended_songs)
                st.plotly_chart(fig2, use_container_width=True)
            
            # Recommendations table
            with st.expander("📋 View Detailed Recommendations Table"):
                display_df = recommended_songs[['track_name', 'artist_name', 'genre', 'release_date', 
                                               'danceability', 'energy', 'valence', 'acousticness']].copy()
                display_df['similarity_score'] = scores
                display_df = display_df.round(3)
                st.dataframe(display_df, use_container_width=True)
    
    with tab2:
        st.markdown("## 📊 Explore the Music Universe")
        st.markdown("*Dive deep into 28,000+ songs and discover patterns*")
        st.markdown("")
        
        # Stats Overview
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.markdown('<div class="metric-card"><h2>🎵</h2><h3>{:,}</h3><p>Total Songs</p></div>'.format(len(df)), unsafe_allow_html=True)
        with col2:
            st.markdown('<div class="metric-card"><h2>🎸</h2><h3>{}</h3><p>Genres</p></div>'.format(df['genre'].nunique()), unsafe_allow_html=True)
        with col3:
            st.markdown('<div class="metric-card"><h2>🎤</h2><h3>{:,}</h3><p>Artists</p></div>'.format(df['artist_name'].nunique()), unsafe_allow_html=True)
        with col4:
            year_span = int(df['release_date'].max() - df['release_date'].min())
            st.markdown('<div class="metric-card"><h2>📅</h2><h3>{}</h3><p>Year Span</p></div>'.format(year_span), unsafe_allow_html=True)
        
        st.markdown("")
        st.markdown("---")
        
        # Genre distribution
        st.markdown("### 🎸 Genre Distribution")
        genre_counts = df['genre'].value_counts().head(10)
        fig = px.bar(x=genre_counts.values, y=genre_counts.index, 
                     orientation='h',
                     labels={'x': 'Count', 'y': 'Genre'},
                     title='Top 10 Genres in Dataset',
                     color=genre_counts.values,
                     color_continuous_scale='Viridis',
                     text=genre_counts.values)
        fig.update_traces(texttemplate='%{text:,}', textposition='outside')
        fig.update_layout(showlegend=False, height=400)
        st.plotly_chart(fig, use_container_width=True)
        
        # Audio features distribution
        st.markdown("---")
        st.markdown("### 🎼 Audio Features Analysis")
        
        col1, col2 = st.columns([1, 2])
        with col1:
            feature_to_plot = st.selectbox("Select feature to visualize:", features)
            
            # Show statistics
            st.markdown(f"**Statistics for {feature_to_plot}:**")
            st.write(f"- Mean: {df[feature_to_plot].mean():.3f}")
            st.write(f"- Median: {df[feature_to_plot].median():.3f}")
            st.write(f"- Std Dev: {df[feature_to_plot].std():.3f}")
            st.write(f"- Min: {df[feature_to_plot].min():.3f}")
            st.write(f"- Max: {df[feature_to_plot].max():.3f}")
        
        with col2:
            fig = px.histogram(df, x=feature_to_plot, 
                              nbins=50,
                              title=f'Distribution of {feature_to_plot.title()}',
                              color_discrete_sequence=['#1DB954'],
                              marginal="box")
            fig.update_layout(showlegend=False, height=400)
            st.plotly_chart(fig, use_container_width=True)
        
        # Songs per year
        st.markdown("---")
        st.markdown("### 📅 Music Timeline")
        year_counts = df['release_date'].value_counts().sort_index()
        fig = px.area(x=year_counts.index, y=year_counts.values,
                     labels={'x': 'Year', 'y': 'Number of Songs'},
                     title='Songs Released Over Time',
                     color_discrete_sequence=['#1DB954'])
        fig.update_traces(fill='tozeroy', line=dict(color='#1DB954', width=3))
        fig.update_layout(hovermode='x unified', height=400)
        st.plotly_chart(fig, use_container_width=True)
        
        # Random songs sample
        st.markdown("---")
        st.markdown("### 🎲 Random Discovery")
        
        col1, col2 = st.columns([1, 3])
        with col1:
            if st.button("🎲 Discover Random Songs", use_container_width=True):
                st.session_state.random_sample = df.sample(5)
        
        with col2:
            if 'random_sample' in st.session_state:
                sample = st.session_state.random_sample
                st.dataframe(
                    sample[['track_name', 'artist_name', 'genre', 'release_date']], 
                    use_container_width=True,
                    hide_index=True,
                    column_config={
                        'track_name': 'Song',
                        'artist_name': 'Artist',
                        'genre': 'Genre',
                        'release_date': st.column_config.NumberColumn('Year', format='%d')
                    }
                )
    
    with tab3:
        st.markdown("## ℹ️ About This System")
        st.markdown("")
        
        # Hero section
        col1, col2 = st.columns([2, 1])
        with col1:
            st.markdown("""
            ### 🎵 AI Music Recommendation System
            
            Welcome to an intelligent music discovery platform powered by **Machine Learning**!
            
            This system uses **Content-Based Filtering** to analyze audio characteristics 
            and recommend songs that match your musical taste.
            """)
        
        with col2:
            st.markdown('<div class="metric-card"><h1>🎧</h1><h3>28,000+</h3><p>Songs Ready to Discover</p></div>', unsafe_allow_html=True)
        
        st.markdown("---")
        
        st.markdown("""
        ### 🔬 How It Works
        
        
        The recommendation process follows these steps:
        """)
        
        # Process steps with visual cards
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.markdown("""
            <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); padding: 1.5rem; border-radius: 15px; color: white; text-align: center; height: 200px;">
                <h2>1️⃣</h2>
                <h4>Feature Extraction</h4>
                <p style="font-size: 0.9rem;">Analyze 6 audio features per song</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown("""
            <div style="background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%); padding: 1.5rem; border-radius: 15px; color: white; text-align: center; height: 200px;">
                <h2>2️⃣</h2>
                <h4>Normalization</h4>
                <p style="font-size: 0.9rem;">Standardize features for fair comparison</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col3:
            st.markdown("""
            <div style="background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%); padding: 1.5rem; border-radius: 15px; color: white; text-align: center; height: 200px;">
                <h2>3️⃣</h2>
                <h4>Similarity Score</h4>
                <p style="font-size: 0.9rem;">Calculate cosine similarity between songs</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col4:
            st.markdown("""
            <div style="background: linear-gradient(135deg, #43e97b 0%, #38f9d7 100%); padding: 1.5rem; border-radius: 15px; color: white; text-align: center; height: 200px;">
                <h2>4️⃣</h2>
                <h4>Recommendations</h4>
                <p style="font-size: 0.9rem;">Return top matching songs</p>
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown("")
        st.markdown("---")
        
        st.markdown("### 🎼 Audio Features Explained")
        
        # Feature explanations in expandable sections
        features_data = {
            "🕺 Danceability": "How suitable a track is for dancing (0.0 to 1.0). Higher values mean more danceable.",
            "⚡ Energy": "Intensity and activity level (0.0 to 1.0). Energetic tracks feel fast, loud, and noisy.",
            "😊 Valence": "Musical positiveness (0.0 to 1.0). High valence = happy/cheerful, Low valence = sad/angry.",
            "🎸 Acousticness": "Whether the track is acoustic (0.0 to 1.0). Higher values indicate more acoustic instruments.",
            "🎼 Instrumentalness": "Predicts if a track contains vocals (0.0 to 1.0). Values > 0.5 indicate instrumental tracks.",
            "🔊 Loudness": "Overall loudness in decibels (dB). Typically ranges from -60 to 0 dB."
        }
        
        cols = st.columns(2)
        for i, (feature, description) in enumerate(features_data.items()):
            with cols[i % 2]:
                with st.expander(f"**{feature}**"):
                    st.write(description)
        
        
        st.markdown("---")
        st.markdown("### 🛠️ Technology Stack")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("""
            **Frontend & UI:**
            - 🎨 **Streamlit** - Interactive web interface
            - 📊 **Plotly** - Dynamic visualizations
            
            **Machine Learning:**
            - 🤖 **scikit-learn** - ML algorithms
            - 📐 **Cosine Similarity** - Recommendation engine
            """)
        
        with col2:
            st.markdown("""
            **Data Processing:**
            - 🐼 **Pandas** - Data manipulation
            - 🔢 **NumPy** - Numerical computing
            
            **Model Features:**
            - ⚡ Real-time recommendations
            - 🎯 Content-based filtering
            """)
        
        st.markdown("---")
        st.markdown("### 📊 Dataset Overview")
        
        # Visual dataset stats
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.markdown("""
            <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); padding: 2rem; border-radius: 15px; color: white; text-align: center;">
                <h1>{:,}</h1>
                <h4>Songs</h4>
                <p>in the database</p>
            </div>
            """.format(len(df)), unsafe_allow_html=True)
        
        with col2:
            st.markdown("""
            <div style="background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%); padding: 2rem; border-radius: 15px; color: white; text-align: center;">
                <h1>{}</h1>
                <h4>Genres</h4>
                <p>to explore</p>
            </div>
            """.format(df['genre'].nunique()), unsafe_allow_html=True)
        
        with col3:
            st.markdown("""
            <div style="background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%); padding: 2rem; border-radius: 15px; color: white; text-align: center;">
                <h1>{:,}</h1>
                <h4>Artists</h4>
                <p>featured</p>
            </div>
            """.format(df['artist_name'].nunique()), unsafe_allow_html=True)
        
        st.markdown("")
        st.markdown("---")
        
        st.markdown("### 🚀 Key Features")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("""
            - ✨ **Real-time Recommendations** - Instant results
            - 🎨 **Interactive Visualizations** - Dynamic charts
            - 🔍 **Smart Search** - Type or select songs
            - 📊 **Data Exploration** - Deep insights
            """)
        
        with col2:
            st.markdown("""
            - 🎯 **Genre Filtering** - Focus on preferences
            - � **Year Range Filter** - Explore by era
            - 🎼 **Audio Analysis** - Feature comparison
            - 💾 **Persistent Model** - Pre-trained & ready
            """)
        
        st.markdown("---")
        
        # Footer
        st.markdown("""
        <div style="text-align: center; padding: 2rem; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); border-radius: 15px; color: white; margin-top: 2rem;">
            <h3>🎵 Made with ❤️ using AI/ML</h3>
            <p>Discover, Explore, and Enjoy Music Like Never Before!</p>
        </div>
        """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()
