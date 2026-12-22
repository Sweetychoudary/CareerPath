
import streamlit as st

from database.auth import sign_up, sign_in
from database.db_service import save_user_profile


def render_auth_page():
    st.title("CareerPath AI")
    st.subheader("Your Personal AI Career Readiness Platform")

    st.divider()

    signup_tab, login_tab = st.tabs(["Create Account", "Login"])

    with signup_tab:
        st.subheader("Create your account")

        with st.form("signup_form"):
            full_name = st.text_input("Full Name")
            email = st.text_input("Email Address")
            password = st.text_input(
                "Password", type="password"
            )
            confirm_password = st.text_input(
                "Confirm Password", type="password"
            )

            submitted = st.form_submit_button(
                "Create Account",
                use_container_width=True
            )

            if submitted:
                if not full_name.strip() or not email.strip():
                    st.error("Please enter your name and email.")
                elif len(password) < 6:
                    st.error("Password must contain at least 6 characters.")
                elif password != confirm_password:
                    st.error("Passwords do not match.")
                else:
                    try:
                        with st.spinner("Creating your account..."):
                            response = sign_up(
                                email.strip(),
                                password,
                                full_name.strip()
                            )

                        if response.user:
                            st.success(
                                "Account created! Check your email "
                                "and confirm your address before logging in."
                            )
                        else:
                            st.error("Account creation was unsuccessful.")

                    except Exception as error:
                        st.error(f"Sign-up failed: {error}")

    with login_tab:
        st.subheader("Welcome back")

        with st.form("login_form"):
            email = st.text_input(
                "Email Address",
                key="login_email"
            )
            password = st.text_input(
                "Password",
                type="password",
                key="login_password"
            )

            submitted = st.form_submit_button(
                "Login",
                use_container_width=True
            )

            if submitted:
                if not email.strip() or not password:
                    st.error("Enter your email and password.")
                else:
                    try:
                        with st.spinner("Logging in..."):
                            client, response = sign_in(
                                email.strip(),
                                password
                            )
                        if response.session and response.user:
                            st.session_state.supabase_client = client
                            st.session_state.auth_user = response.user

                            try:
                                save_user_profile(client, response.user)
                                st.success("Login successful! Profile saved.")
                            except Exception as error:
                                st.warning(f"Logged in, but profile could not be saved: {error}")

                            st.rerun()
                        else:
                            st.error(
                                "Login failed. Please verify your email."
                            )

                    except Exception as error:
                        st.error(f"Login failed: {error}")
