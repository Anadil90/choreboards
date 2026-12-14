//Validations for the signup form
const form = document.getElementById("signup-form");

const firstName = document.getElementById("first_name");
const lastName = document.getElementById("last_name");
const email = document.getElementById("email");
const password = document.getElementById("password");

function setError(input, message) {
    const formGroup = input.parentElement;
    const errorDisplay = formGroup.querySelector(".error-message");

    formGroup.classList.add("invalid");
    formGroup.classList.remove("valid");

    errorDisplay.textContent = message;
}

function setSuccess(input) {
    const formGroup = input.parentElement;
    const errorDisplay = formGroup.querySelector(".error-message");

    formGroup.classList.remove("invalid");
    formGroup.classList.add("valid");

    errorDisplay.textContent = "";
}

function validateEmail(emailValue) {
    const regex =
        /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

    return regex.test(emailValue);
}

form.addEventListener("submit", (e) => {

    let valid = true;

    if (firstName.value.trim().length < 2) {
        setError(firstName, "First name must be at least 2 characters.");
        valid = false;
    } else {
        setSuccess(firstName);
    }

    if (lastName.value.trim().length < 2) {
        setError(lastName, "Last name must be at least 2 characters.");
        valid = false;
    } else {
        setSuccess(lastName);
    }

    if (!validateEmail(email.value.trim())) {
        setError(email, "Enter a valid email address.");
        valid = false;
    } else {
        setSuccess(email);
    }

    if (password.value.length < 8) {
        setError(
            password,
            "Password must contain at least 8 characters."
        );
        valid = false;
    } else {
        setSuccess(password);
    }

    if (!valid) {
        e.preventDefault();
    }
});