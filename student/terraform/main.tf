terraform {
  required_providers {
    aws = {
      source = "hashicorp/local"
      version = "aws ~/ >6.0"
    }

    tls = {
      source = "hashicorp/tls"
    }
  }
}
resource"aws_subnet" "public_subnet"{
  vpc_id              = aws_vpc.my_vpc.id
  cidr_block          = "192.168.5.0/25"
  tags={
    Name="public_subnet" 
  }
}
resource "aws_subnet" "private_subnet"{
  vpc_id              = aws_vpc.my_vpc.id
  cidr_block          = "192.168.5.128/25"
  tags= {
    Name="private_subnet"
  }     
}
