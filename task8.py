from tensorflow.keras.callbacks import EarlyStopping

early_stop = EarlyStopping(
    monitor='val_loss',      # track validation loss
    patience=3,              # stop after 3 epochs of no improvement
    restore_best_weights=True  # restore best model weights
)
model.fit(
    X_train, y_train,
    validation_data=(X_val, y_val),
    epochs=50,
    callbacks=[early_stop]
)