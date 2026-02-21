New-Item -ItemType Directory -Force -Path .\checkpoints | Out-Null
New-Item -ItemType Directory -Force -Path .\gfpgan\weights | Out-Null

function Download($url, $out) {
    if (-not (Test-Path $out)) {
        Write-Host "Downloading $out ..."
        Invoke-WebRequest -Uri $url -OutFile $out -UseBasicParsing
        Write-Host "Done: $out"
    } else {
        Write-Host "Already exists: $out"
    }
}

# SadTalker core models
Download "https://github.com/OpenTalker/SadTalker/releases/download/v0.0.2-rc/mapping_00109-model.pth.tar" ".\checkpoints\mapping_00109-model.pth.tar"
Download "https://github.com/OpenTalker/SadTalker/releases/download/v0.0.2-rc/mapping_00229-model.pth.tar" ".\checkpoints\mapping_00229-model.pth.tar"
Download "https://github.com/OpenTalker/SadTalker/releases/download/v0.0.2-rc/SadTalker_V0.0.2_256.safetensors" ".\checkpoints\SadTalker_V0.0.2_256.safetensors"
Download "https://github.com/OpenTalker/SadTalker/releases/download/v0.0.2-rc/SadTalker_V0.0.2_512.safetensors" ".\checkpoints\SadTalker_V0.0.2_512.safetensors"

# GFPGAN face enhancer (makes face crisp + HD post-generation)
Download "https://github.com/xinntao/facexlib/releases/download/v0.1.0/alignment_WFLW_4HG.pth" ".\gfpgan\weights\alignment_WFLW_4HG.pth"
Download "https://github.com/xinntao/facexlib/releases/download/v0.1.0/detection_Resnet50_Final.pth" ".\gfpgan\weights\detection_Resnet50_Final.pth"
Download "https://github.com/TencentARC/GFPGAN/releases/download/v1.3.0/GFPGANv1.4.pth" ".\gfpgan\weights\GFPGANv1.4.pth"
Download "https://github.com/xinntao/facexlib/releases/download/v0.2.2/parsing_parsenet.pth" ".\gfpgan\weights\parsing_parsenet.pth"

Write-Host ""
Write-Host "All models downloaded. Ready to run SadTalker."
