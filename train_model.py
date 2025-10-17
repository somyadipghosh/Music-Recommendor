import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.metrics.pairwise import cosine_similarity
import pickle

def load_and_preprocess_data():
    """Load and preprocess the music dataset"""
    print("Loading dataset...")
    df = pd.read_csv('dataset/tcc_ceds_music.csv')
    
    # Drop the first unnamed column if it exists
    if 'Unnamed: 0' in df.columns:
        df = df.drop('Unnamed: 0', axis=1)
    
    print(f"Dataset loaded: {len(df)} songs")
    print(f"Columns: {df.columns.tolist()}")
    
    # Handle missing values
    df = df.dropna()
    
    return df

def prepare_features(df):
    """Prepare feature matrix for similarity calculation"""
    print("\nPreparing features...")
    
    # Select audio features for similarity calculation
    audio_features = [
        'danceability', 'loudness', 'acousticness', 
        'instrumentalness', 'valence', 'energy'
    ]
    
    # Create feature matrix
    feature_matrix = df[audio_features].copy()
    
    # Standardize features
    scaler = StandardScaler()
    feature_matrix_scaled = scaler.fit_transform(feature_matrix)
    
    print(f"Feature matrix shape: {feature_matrix_scaled.shape}")
    
    return feature_matrix_scaled, scaler, audio_features

def calculate_similarity_matrix(feature_matrix):
    """Calculate cosine similarity between all songs"""
    print("\nCalculating similarity matrix...")
    similarity_matrix = cosine_similarity(feature_matrix)
    print(f"Similarity matrix shape: {similarity_matrix.shape}")
    
    return similarity_matrix

def save_model_artifacts(df, similarity_matrix, scaler, audio_features):
    """Save all model artifacts"""
    print("\nSaving model artifacts...")
    
    # Save processed dataframe
    df.to_csv('model/processed_data.csv', index=False)
    
    # Save similarity matrix
    np.save('model/similarity_matrix.npy', similarity_matrix)
    
    # Save scaler
    with open('model/scaler.pkl', 'wb') as f:
        pickle.dump(scaler, f)
    
    # Save feature names
    with open('model/features.pkl', 'wb') as f:
        pickle.dump(audio_features, f)
    
    print("All artifacts saved successfully!")

def main():
    """Main training pipeline"""
    print("=" * 60)
    print("MUSIC RECOMMENDATION SYSTEM - MODEL TRAINING")
    print("=" * 60)
    
    # Create model directory if it doesn't exist
    import os
    os.makedirs('model', exist_ok=True)
    
    # Load and preprocess data
    df = load_and_preprocess_data()
    
    # Prepare features
    feature_matrix, scaler, audio_features = prepare_features(df)
    
    # Calculate similarity matrix
    similarity_matrix = calculate_similarity_matrix(feature_matrix)
    
    # Save all artifacts
    save_model_artifacts(df, similarity_matrix, scaler, audio_features)
    
    print("\n" + "=" * 60)
    print("TRAINING COMPLETED SUCCESSFULLY!")
    print("=" * 60)
    
    # Print some statistics
    print(f"\nDataset Statistics:")
    print(f"Total songs: {len(df)}")
    print(f"Genres: {df['genre'].nunique()}")
    print(f"Artists: {df['artist_name'].nunique()}")
    print(f"\nTop 5 Genres:")
    print(df['genre'].value_counts().head())

if __name__ == "__main__":
    main()
