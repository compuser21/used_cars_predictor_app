import streamlit as st
from prediction import predict

price = 0

st.title('Used Car Price Prediction')
st.header('A machine learning project that predicts the price of used cars using Scikit-learn.')

st.text('This app uses machine learning to predict the price of a used car. It loads a pre-trained linear regression model, which takes as input various features of the car, such as the manufacturing year, the number of kilometers driven, the fuel type, the transmission type, and the engine size. The app preprocesses the input data by encoding categorical features and adding new features, such as the age of the car.')
st.markdown('GitHub: [@compuser21](https://github.com/compuser21)')

col1, col2 = st.columns(2)

with col1:
    st.header('Enter properties of the car:')
    
    car_brand = st.selectbox('Car Brand', ('Maruti', 'Hyundai', 'Honda', 'Tata', 'Renault', 'KIA', 'Mahindra', 'Ford', 'Volkswagen', 'Nissan', 'MG', 'Toyota', 'Datsun', 'Skoda', 'Jeep'))
    year = st.slider('Manufacturing Year', 2010, 2026, value=2017)
    km_driven = st.number_input('Km driven', 0, 500000, value=50000)
    engine_capacity = st.number_input('Engine Capacity (CC)', 500, 3000, value=1500)
    transmission = st.selectbox('Transmission', ('Manual', 'Automatic'))
    ownership = st.selectbox('Ownership', ('1st owner', '2nd owner', '3rd owner'))

    if st.button('🔍Predict', width='stretch'):
        price = predict(car_brand, year, km_driven, engine_capacity, transmission, ownership)
        
with col2:
    st.header('Prediction result:')
    st.subheader(f'Price: {round(price * 0.0726)} CNY 🇨🇳')
    st.text('Approximately:')
    st.text(f'{round(price * 0.0109)} USD 🇺🇸')
    st.text(f'{round(price * 0.0185)} AZN 🇦🇿')
    st.text(f'{round(price)} INR 🇮🇳')
    
    st.subheader('Selected car')
    
    col1, col2 = st.columns(2, gap='small')
    
    with col1:
        with st.container(border=True, gap='small'):
            st.text('Car Brand')
            st.text(car_brand)
            
        with st.container(border=True, gap='small'):
            st.text('Year')
            st.text(year)
                    
        with st.container(border=True, gap='small'):
            st.text('Km driven')
            st.text(km_driven)
            
    with col2:
        with st.container(border=True, gap='small'):
            st.text('Engine Capacity')
            st.text(engine_capacity)
            
        with st.container(border=True, gap='small'):
            st.text('Transmission')
            st.text(transmission)
                    
        with st.container(border=True, gap='small'):
            st.text('Ownership')
            st.text(ownership)
    