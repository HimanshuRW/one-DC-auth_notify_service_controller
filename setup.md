## Download the Dockerfile.dev
- Go to Google Drive > [Deployment](https://drive.google.com/drive/folders/1YCQxcSp4WZkDF-pMtJsZvf_wJXw7x35n)
- Download `%2FBackend%2Fservice_controller%2FDockerfile.dev` and save as <span style="color:salmon">*Dockerfile.dev*</span>. in `service_controller`

## Docker-compose-dev.yaml
from `your_service : `
- remove the code : `image: registry.gitlab.com/vs3054637/1dc/service_controller:dev`
- add the code :
    ```dockerfile
    build:
        context: ./service_controller
        dockerfile: Dockerfile.dev
    volumes:
        - ./service_controller/service_controller:/app/service_controller
        - /app/service_controller/node_modules  # Prevent overwriting node_modules with local volume
    ```

## make the it all run 
`docker-compose -f docker-compose-dev.yml up --build`

docker logs -f 
docker logs -f 421522f76065767153856d531f0d60ae042cf5256c4cbd8c0d52e4a3dcc4cce5 | ForEach-Object { Write-Host $_ -ForegroundColor Yellow }