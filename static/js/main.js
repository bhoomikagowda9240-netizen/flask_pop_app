document.addEventListener('DOMContentLoaded', () => {
  const computeBtn = document.getElementById('computeBtn');
  const resultBox = document.getElementById('result');

  computeBtn.addEventListener('click', async () => {
    const data = {
      itemName: document.getElementById('itemName').value,
      carat: parseFloat(document.getElementById('carat').value) || 0,
      goldRate: parseFloat(document.getElementById('goldRate').value) || 0,
      grossWeight: parseFloat(document.getElementById('grossWeight').value) || 0,
      netWeight: parseFloat(document.getElementById('netWeight').value) || 0,
      labourCharge: parseFloat(document.getElementById('labourCharge').value) || 0,
      labourPerGram: parseFloat(document.getElementById('labourPerGram').value) || 0,
      discountOnLabour: parseFloat(document.getElementById('discountOnLabour').value) || 0,
      otherCharges: parseFloat(document.getElementById('otherCharges').value) || 0,
      exchangeGold: document.getElementById('exchangeGold').value,
      oldGoldCarat: parseFloat(document.getElementById('oldGoldCarat').value) || 0,
      oldGoldWeight: parseFloat(document.getElementById('oldGoldWeight').value) || 0,
      stones: [] // placeholder for future stone entries
    };

    // Disable button to prevent multiple clicks
    computeBtn.disabled = true;
    computeBtn.textContent = "Saving...";

    try {
      const response = await fetch('/save', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(data)
      });

      const result = await response.json();

      if (result.success) {
        resultBox.innerHTML = `
          <div class="alert alert-success">
            Transaction saved successfully!<br>
            <strong>Net Payable:</strong> ₹${result.net_payable.toFixed(2)}
          </div>`;
      } else {
        resultBox.innerHTML = `<div class="alert alert-danger">Error: ${result.error}</div>`;
      }
    } catch (err) {
      resultBox.innerHTML = `<div class="alert alert-danger">Network Error: ${err.message}</div>`;
    }

    computeBtn.disabled = false;
    computeBtn.textContent = "Compute & Save";
  });
});
