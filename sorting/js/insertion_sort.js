function insertion_sort(arr) {
  let n = arr.length;

  for (let i = 1; i < n; i++) {
    let key = arr[i];
    let j = i - 1;
    while (j >= 0 && arr[j] > key) {
      arr[j + 1] = arr[j];
      j--;
    }

    arr[j + 1] = key;
  }
}

let arr = [3, 4, 2, 5, 1, 6];
console.log("Before sorting: ", arr);
insertion_sort(arr);
console.log("After Sorting: ", arr);
