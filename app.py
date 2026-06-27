import streamlit as st

col1,col2 = st.columns([1,2])
col1.title("Weight converter")

UNIT_gm={"Kilogram[KG]":1000,
        "grams[g]":1,
        "Pounds[lbs]":453.592}


with st.form("Weight form"):
    st.write("Weight converter")
    input_wt=st.number_input("input weight")
    submit=st.form_submit_button("Compute")

    from_unit=st.selectbox("Convert from",UNIT_gm.keys())
    to_unit=st.selectbox("Convert to",UNIT_gm.keys())
    
    if submit:
        #Convert to grams
        wt_gm=input_wt*UNIT_gm[from_unit]
        soln=wt_gm/UNIT_gm[to_unit]
        st.metric(label=f"Converted Weight ({to_unit})", value=f"{soln:.2f}")

col3,col4 = st.columns([1,2])
col3.title("Length Converter")

UNIT_ln={"Kilometre[Kms]":1000,
        "metres[m]":1,
        "Miles":1609.34}


with st.form("Length form"):
    st.write("Length converter")
    input_ln=st.number_input("input Length")
    submit=st.form_submit_button("Compute")

    from_unit=st.selectbox("Convert from",UNIT_ln.keys())
    to_unit=st.selectbox("Convert to",UNIT_ln.keys())
    
    if submit:
        #Convert to metres then reconvert it back to 
        ln_m=input_ln*UNIT_ln[from_unit]
        soln=ln_m/UNIT_ln[to_unit]
        st.metric(label=f"Converted length ({to_unit})", value=f"{soln:.2f}")

col4,col5 = st.columns([1,2])
col4.title("Temperature")

with st.form("Temp converter"):
    st.write("Temperature converter")
    input_tmp=st.number_input("input temperature")
    submit=st.form_submit_button("Compute")

    temp_units=("Kelvin","Celsius(C)","Fahrenheit(F)")

    from_unit=st.selectbox("Convert from",temp_units)
    to_unit=st.selectbox("Convert to",temp_units)
    
    if submit:
        #Convert to metres then reconvert it back to 
        if from_unit=="Kelvin":
            in_C=input_tmp-273
        elif from_unit=="Fahrenheit(F)":
            in_C=(input_tmp-32)*(5/9)
        else:
            in_C=input_tmp

        if to_unit=="Kelvin":
            soln=in_C+273
        elif to_unit=="Fahrenheit(F)":
            soln=(in_C*(9/5))+32
        else:
            soln=in_C


        st.metric(label=f"Converted Weight ({to_unit})", value=f"{soln:.2f}")