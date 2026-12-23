import streamlit as st

st.title("Snowflake Connection Test")

try:
    cnx = st.connection("snowflake")
    session = cnx.session()

    result = session.sql("""
        SELECT
            CURRENT_DATABASE() AS DATABASE_NAME,
            CURRENT_SCHEMA() AS SCHEMA_NAME,
            CURRENT_ROLE() AS ROLE_NAME,
            CURRENT_WAREHOUSE() AS WAREHOUSE_NAME
    """).collect()

    st.success("Successfully connected to Snowflake!")

    st.dataframe(result)

except Exception as e:
    st.error(f"Snowflake connection failed: {e}")
