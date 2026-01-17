

<!DOCTYPE html>
<html>
<head>
  <title>Blood Donation System</title>
</head>
<body>

<h2>User Registration</h2>

<form method="POST"  action="http://127.0.0.1:8000/donation-form/">
  <input type="text" name="name" placeholder="Full Name" required><br><br>
  <input type="email" name="email" placeholder="Email" required><br><br>
  <input type="tel" name="phone" placeholder="Phone Number" required><br><br>

  <select name="blood" required>
    <option value="">Select Blood Group</option>
    <option>A+</option><option>A-</option>
    <option>B+</option><option>B-</option>
    <option>AB+</option><option>AB-</option>
    <option>O+</option><option>O-</option>
  </select><br><br>

  <select name="role" required>
    <option value="">Donate or Receive</option>
    <option value="donor">Donate Blood</option>
    <option value="recipient">Receive Blood</option>
  </select><br><br>

  <button type="submit">Continue</button>
</form>

</body>
</html>


