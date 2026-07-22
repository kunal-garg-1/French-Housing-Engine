from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import pandas as pd
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles

# 1. Initialize the API Engine
app = FastAPI(title="Île-de-France Real Estate API")

# 2. Load the Freeze-Dried Brain and its memory of the columns
model = joblib.load('idf_real_estate_model.pkl')
model_columns = joblib.load('model_columns.pkl')

# 3. Define the exact format of the JSON request we expect
class PropertyData(BaseModel):
    surface_reelle_bati: float
    nombre_pieces_principales: int
    longitude: float
    latitude: float
    type_local_Maison: bool

# 4. Create the /predict Endpoint (This is the bridge!)
@app.get("/", response_class=HTMLResponse)
async def get_index():
    with open("templates/index.html", "r") as f:
        return f.read()
    
@app.post("/predict")
def predict_price(data: PropertyData):
    # Convert the incoming JSON into a dictionary
    input_data = data.dict()
    
    # Turn it into a Pandas DataFrame (exactly like Colab)
    df = pd.DataFrame([input_data])
    
    # Crucial Step: Force the DataFrame to perfectly match the 40 columns the model trained on
    # Any missing columns (like other property types) get filled with 0 (False)
    df = df.reindex(columns=model_columns, fill_value=0)
    
    # Run the brain!
    prediction = model.predict(df)[0]
    
    # Send back the JSON response
    return {"predicted_price_euros": round(prediction, 2)}