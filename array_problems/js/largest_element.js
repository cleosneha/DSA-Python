const find_largest = (arr) => {
  let maximum = arr[0];
  for (let i = 0; i < arr.length; i++) {
    if (arr[i] > maximum) {
      maximum = arr[i];
    }
  }
  return maximum;
};

arr = [3, 2, 4, 5, 6, 1];
maximum = find_largest(arr);
console.log("Largest Element: ", maximum);

// for of loop

const find_largest_2 = (arr) => {
  maximum = arr[0];
  for (const num of arr) {
    if (num > maximum) {
      maximum = num;
    }
  }
  return maximum;
};

arr = [3, 2, 4, 5, 6, 1];
maximum = find_largest_2(arr);
console.log("Largest Element: ", maximum);

// using Math.max
const find_largest_3 = (arr) => {
  maximum = Math.max(...arr);
  return maximum;
};

arr = [3, 2, 4, 5, 6, 1];
maximum = find_largest_3(arr);
console.log("Largest Element: ", maximum);

// using reduce

const find_largest_4 = (arr) => {
  return arr.reduce((max, curr) => (curr > max ? curr : max));
};
