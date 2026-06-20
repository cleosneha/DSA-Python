function frequencyCalculation(arr, n) {
  const map = new Map();

  for (let i = 0; i < n; i++) {
    map.set(arr[i], (map.get(arr[i]) || 0) + 1);
  }

  let maxFreq = 0;
  let minFreq = n;
  let maxEle = null;
  let minEle = null;

  map.forEach((value, key) => {
    if (value > maxFreq) {
      maxFreq = value;
      maxEle = key;
    }
    if (value < minFreq) {
      minFreq = value;
      minEle = key;
    }
  });

  console.log("max frequency", maxFreq, "is of element", maxEle);
  console.log("min frequency", minFreq, "is of element", minEle);
}

const list = [1, 2, 4, 3, 3, 2, 3, 5];
frequencyCalculation(list, list.length);
