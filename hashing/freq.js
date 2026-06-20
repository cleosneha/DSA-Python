function frequency(arr, n) {
  let map = new Map();

  for (let i = 0; i < arr.length; i++) {
    map.set(arr[i], (map.get(arr[i]) || 0) + 1);
  }

  map.forEach((value, key) => {
    console.log(key, ": ", value);
  });
}

list = [1, 2, 3, 4, 5, 2, 1, 4];

frequency(list, list.length);
