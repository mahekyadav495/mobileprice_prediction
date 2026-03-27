import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import pickle

data = pd.DataFrame({
    'ram': [2,3,4,6,8,12,4,6,8,3],
    'storage': [32,32,64,128,128,256,64,128,256,64],
    'battery': [3000,3500,4000,4500,5000,6000,4200,4800,5500,3800],
    'price_range': [0,0,1,2,2,3,1,2,3,1]
})

X = data[['ram','storage','battery']]
y = data['price_range']

model = RandomForestClassifier()
model.fit(X, y)

pickle.dump(model, open('model.pkl', 'wb'))

print("Model trained and saved successfully!")
