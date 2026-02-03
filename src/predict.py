import pickle
import numpy as np


with open("model/linear_model.pkl", "rb") as f:
    model = pickle.load(f)


def predict_price(features):

    features = np.array(features).reshape(1, -1)

    return model.predict(features)[0]
