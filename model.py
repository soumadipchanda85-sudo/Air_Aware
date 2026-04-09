import pickle

# Load trained model
model = pickle.load(open('model.pkl', 'rb'))

def predict_future():
    import pandas as pd
    
    years = pd.DataFrame({
        'Year': [2026,2027,2028,2029,2030]
    })
    
    pred = model.predict(years)
    
    # Convert to normal float
    result = [float(round(p,2)) for p in pred]
    
    return result