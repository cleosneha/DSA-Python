function bubble_sort(arr) {
  const n = arr.length;
  let swapped = false;
  for (let i = 0; i < n - 1; i++) {
    swapped = false;
    for (let j = 0; j < n - i - 1; j++) {
      if (arr[j + 1] < arr[j]) {
        let temp = arr[j + 1];
        arr[j + 1] = arr[j];
        arr[j] = temp;
        swapped = true;
      }
    }
    if (swapped === false) {
      break;
    }
  }
}

let arr = [3, 4, 5, 2, 6, 1];

console.log("Before sorting: ", arr);

bubble_sort(arr);

console.log("After Sorting: ", arr);
