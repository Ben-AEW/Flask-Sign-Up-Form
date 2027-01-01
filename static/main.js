const passwordInput = document.getElementById("password");
const submit_btn = document.getElementById("submit_btn");

const isValidPassword = (password) => {
    const regex = /^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[\W_]).{8,}$/;
    return regex.test(password);
};

submit_btn.addEventListener("click", (e) => {
    // Read the value at the exact moment the button is clicked
    const currentPassword = passwordInput.value;

    if (!isValidPassword(currentPassword)) {
        e.preventDefault(); // Stops the form from submitting
        alert("Password must be at least 8 characters and include uppercase, lowercase, a number, and a special character.");
    }
});
