import tensorflow as tf
from tensorflow.keras import layers

# Create augmentation pipeline
data_augmentation = tf.keras.Sequential([
    layers.RandomRotation(factor=0.055),   # ~±20 degrees (20/360 ≈ 0.055)
    layers.RandomFlip("horizontal"),       # horizontal flip
    layers.RandomZoom(height_factor=0.2, width_factor=0.2)  # zoom ±20%
])

model = tf.keras.Sequential([
    data_augmentation,  # Apply augmentation first
    layers.Rescaling(1./255),
    
    layers.Conv2D(32, (3,3), activation='relu'),
    layers.MaxPooling2D(),
    
    layers.Flatten(),
    layers.Dense(64, activation='relu'),
    layers.Dense(10, activation='softmax')
])