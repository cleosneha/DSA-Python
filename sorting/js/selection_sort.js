function selection_sort(arr) {
  n = arr.length;
  for (let i = 0; i < n - 1; i++) {
    min = i;
    for (let j = i + 1; j < n; j++) {
      if (arr[j] < arr[min]) {
        min = j;
      }
    }
    let temp = arr[i];
    arr[i] = arr[min];
    arr[min] = temp;
  }

  console.log("After sorting: ", arr);
}

list = [4, 3, 2, 5, 6, 1];
console.log("Before sorting: ");
console.log(list);

selection_sort(list);
