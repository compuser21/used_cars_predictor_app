import streamlit as st
from prediction import predict
from i18n import init_lang, t, language_toggle

price = 0

init_lang()

st.title(t('title'))
language_toggle()
st.header(t('header'))

st.text(t('description'))
st.markdown('GitHub: [@compuser21](https://github.com/compuser21)')

col1, col2 = st.columns(2)

with col1:
    st.header(t('properties'))
    
    car_brand = st.selectbox(t('car_brand'), ('Maruti', 'Hyundai', 'Honda', 'Tata', 'Renault', 'KIA', 'Mahindra', 'Ford', 'Volkswagen', 'Nissan', 'MG', 'Toyota', 'Datsun', 'Skoda', 'Jeep'))
    year = st.slider(t('year'), 2010, 2026, value=2017)
    km_driven = st.number_input(t('km_driven'), 0, 500000, value=50000)
    engine_capacity = st.number_input(t('engine_capacity'), 500, 3000, value=1500)
    
    transmission_map = {
        "Manual": t('manual'),
        "Automatic": t('automatic')
    }
    
    ownership_map = {
        '1st owner': t('1st owner'),
        '2nd owner': t('2nd owner'),
        '3rd owner': t('3rd owner')
    }
    
    transmission = st.selectbox(t('transmission'), options=('Manual', 'Automatic'), format_func=lambda x: transmission_map[x])
    ownership = st.selectbox(t('ownership'), options=('1st owner', '2nd owner', '3rd owner'),format_func=lambda x: ownership_map[x])

    if st.button(t('predict'), width='stretch'):
        price = predict(car_brand, year, km_driven, engine_capacity, transmission, ownership)
        
with col2:
    st.header(t('prediction_result'))
    st.subheader(f'{t('price')} {round(price * 0.0726)} CNY 🇨🇳')
    st.text(t('approximately'))
    st.text(f'{round(price * 0.0109)} USD 🇺🇸')
    st.text(f'{round(price * 0.0185)} AZN 🇦🇿')
    st.text(f'{round(price)} INR 🇮🇳')
    
    st.subheader(t('selected_car'))
    
    col1, col2 = st.columns(2, gap='small')
    
    with col1:
        with st.container(border=True, gap='small'):
            st.text(t('car_brand'))
            st.text(car_brand)
            
        with st.container(border=True, gap='small'):
            st.text(t('year'))
            st.text(year)
                    
        with st.container(border=True, gap='small'):
            st.text(t('km_driven'))
            st.text(km_driven)
            
    with col2:
        with st.container(border=True, gap='small'):
            st.text(t('engine_capacity'))
            st.text(engine_capacity)
            
        with st.container(border=True, gap='small'):
            st.text(t('transmission'))
            st.text(transmission)
                    
        with st.container(border=True, gap='small'):
            st.text(t('ownership'))
            st.text(ownership)
    