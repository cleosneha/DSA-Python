function check(arr) {
  let n = arr.length;
  let count = 0;
  for (let i = 1; i < n; i++) {
    if (arr[i - 1] > arr[i]) {
      count++;
    }
  }
  if (arr[n - 1] > arr[0]) {
    count++;
  }

  return count <= 1;
}

arr = [3, 4, 5, 1, 2];

console.log(check(arr));
