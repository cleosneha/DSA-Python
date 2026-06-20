function merge(arr, low, mid, high) {
  let temp = [];

  let left = low;
  let right = mid + 1;

  while (left <= mid && right <= high) {
    if (arr[left] < arr[right]) {
      temp.push(arr[left++]);
    } else {
      temp.push(arr[right++]);
    }
  }

  while (left <= mid) {
    temp.push(arr[left++]);
  }

  while (right <= high) {
    temp.push(arr[right++]);
  }

  for (let i = low; i <= high; i++) {
    arr[i] = temp[i - low];
  }
}

function merge_sort(arr, low, high) {
  if (low >= high) return;

  let mid = Math.floor((low + high) / 2);

  merge_sort(arr, low, mid);
  merge_sort(arr, mid + 1, high);
  merge(arr, low, mid, high);
}

let arr = [3, 4, 5, 6, 2, 1];

console.log("Before sorting: ", arr);

merge_sort(arr, 0, arr.length - 1);

console.log("After sorting: ", arr);
