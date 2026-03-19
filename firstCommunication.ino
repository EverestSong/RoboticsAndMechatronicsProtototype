
int counter = 0;

void setup() {
  Serial.begin(9600);
  
  while (!Serial) {
    
  }
}

void loop() {
  if (Serial.available()) {
    String message = Serial.readStringUntil('\n');
    message = message + " " + String(counter);
    counter++;
    
    Serial.println(message);
  }
}
