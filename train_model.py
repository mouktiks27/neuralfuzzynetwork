encoder = LabelEncoder()
y = encoder.fit_transform(zy)

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Build neural network
model = Sequential()
model.add(Dense(16, activation='relu', input_shape=(X.shape[1],)))
model.add(Dense(12, activation='relu'))
model.add(Dense(len(np.unique(y)), activation='softmax'))

# Compile model
model.compile(
    optimizer='adam',
    loss='sparse_categorical_crossentropy',
    metrics=['accuracy']
)

# Train model
model.fit(X_train, y_train, epochs=50)

# Save model
model.save("model.h5")

print("Model Trained Successfully")