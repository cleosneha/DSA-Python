function bubble_sort(arr, n) {
  if (n === 1) {
    return;
  }

  let did_swap = false;

  for (let j = 0; j < n - 1; j++) {
    if (arr[j + 1] < arr[j]) {
      temp = arr[j + 1];
      arr[j + 1] = arr[j];
      arr[j] = temp;
      did_swap = true;
    }
  }

  if (did_swap === false) {
    return;
  }

  bubble_sort(arr, n - 1);
}

let arr = [3, 2, 4, 5, 1, 6];

console.log("Before sorting: ", arr);

bubble_sort(arr, arr.length);

console.log("After sorting: ", arr);
