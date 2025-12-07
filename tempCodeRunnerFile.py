
# x_train, x_test, y_train, y_test = train_test_split(X, y, test_size= 0.2, random_state = 42)

# # define the model
# model = RandomForestClassifier(
#     n_estimators=200,
#     max_depth=25,
#     min_samples_leaf=3,
#     max_features='sqrt',
#     n_jobs=-1,
#     random_state=42,
#     verbose=1
# )
# # train the model
# model.fit(x_train, y_train)

# # predict the model
# y_pred = model.predict(x_test)

# # find accuracy of the model
# accuracy = accuracy_score(y_test, y_pred)
# print(accuracy)

# # save the trained model
# joblib.dump(model, 'trained_model.pkl')