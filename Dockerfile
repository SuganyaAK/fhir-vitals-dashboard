## for my understanding- Dockerfile contains the instructions to build an image so that it can be used to run the container.
# Use a small, official Python base image
FROM python:3.11-slim
 
# Set the working directory inside the container
WORKDIR /app
 
# Copy only the dependency list first (better build caching)
COPY requirements.txt .
 
# Install dependencies - this is nothing pip install requests in CI 
RUN pip install --no-cache-dir -r requirements.txt
 
# Copy the rest of the project files into the container
COPY . .
 
# Default command: run the upload script when the container starts
CMD ["python", "upload_fhir_resources.py"]

## to build the image, run the following command in the terminal:
# docker build -t fhir_vitals_dashboard .   here -t is to set the nam eof the image as given int he command 
# and . is to specify from where to build the image , in this case dot meaning curretn directory 