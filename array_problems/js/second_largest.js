function second_largest(arr) {
  let largest = -Infinity;
  let sec_largest = -Infinity;

  for (const num of arr) {
    if (num > largest) {
      sec_largest = largest;
      largest = num;
    } else if (largest > num > sec_largest) {
      sec_largest = num;
    }
  }

  return sec_largest === -Infinity ? null : sec_largest;
}

arr = [3, 4, 5, 6, 2, 1];

const sec_largest = second_largest(arr);

console.log(sec_largest);
