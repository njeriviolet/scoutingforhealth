
<!DOCTYPE html>
<html>
<head>
  <title>Donor Form</title>
</head>
<body>

<h2>Donor Information</h2>

<form method="POST" action="http://127.0.0.1:8000/donor-form/">
  Last Donation Date:<br>
  <input type="date" name="last_donation"><br><br>

  Availability:<br>
  <select name="availability" required>
    <option value="">Select</option>
    <option>Yes</option>
    <option>No</option>
  </select><br><br>

  City:<br>
  <input type="text" name="city" required><br><br>

  <button type="submit">Submit Donor Form</button>
</form>

</body>
</html>

